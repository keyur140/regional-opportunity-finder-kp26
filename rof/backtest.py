# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""The history test: pretend each year is 'today', predict, and check against what really happened."""
from __future__ import annotations

import json
import os
import re
import logging
from pathlib import Path

import numpy as np
import pandas as pd

from .complexity import panel
from .features import cutoff_table
from .methods.baselines import MLModel, SklearnModel, score_density, score_random, tune_params
from .methods.llm_rank import rerank_place
from .stats import add_holm, paired_compare, place_metrics

log = logging.getLogger("rof")
# Benchmark methods. Confirmatory (preregistered) comparisons use A_density, B_ml and each C_<model>;
# the others are descriptive reference points. New methods can be added with the same (table -> scores) shape.
METHODS = ["R_random", "A_density", "B1_logit", "B2_forest", "B_ml"]  # plus one "C_<model>" per language model


def c_name(model: str) -> str:
    return "C_" + re.sub(r"[^A-Za-z0-9.]+", "-", model).strip("-")


class GroupData:
    """One outcome at one level (for example exports of countries)."""

    def __init__(self, df: pd.DataFrame, cfg: dict):
        self.df = df
        self.years, self.places, self.acts, self.X = panel(df)
        # Census data have gaps between years (for example 1990, 1998, 2005, 2013): one census = one 'today' year,
        # and the outcome is the next census. Yearly data keep the normal rules.
        self.census = bool(len(self.years) > 1 and np.any(np.diff(np.asarray(self.years, dtype=int)) > 1))
        self.cfg = {**cfg, "census_mode": True, "smooth_years": 1} if self.census else cfg
        self._cache: dict = {}

    def cutoffs(self, bt: dict) -> list[int]:
        """The 'today' years of the history test for this group."""
        last_cut = int(bt.get("last_cutoff", 9999))
        if self.census:
            return [int(y) for y in self.years[:-1] if int(y) <= last_cut]
        first = int(self.years[0]) + int(self.cfg.get("smooth_years", 3)) - 1
        return [c for c in range(max(first, int(bt["first_cutoff"])), int(self.years[-1])) if c <= last_cut]

    def primary(self, bt: dict) -> int:
        """The preregistered main 'today' year of this group (plan 1.2): primary_cutoff (2015) for yearly data,
        census_primary_cutoff (2005, outcome = the 2013 census) for census data."""
        return int(bt.get("census_primary_cutoff", 2005)) if self.census else int(bt["primary_cutoff"])

    def table(self, cutoff: int, horizon: int) -> pd.DataFrame:
        key = (cutoff, horizon)
        if key not in self._cache:
            self._cache[key] = cutoff_table(self.years, self.places, self.acts, self.X, cutoff, horizon, self.cfg)
        return self._cache[key]

    def train_set(self, cutoff: int, horizon: int, max_rows: int, seed: int) -> pd.DataFrame:
        """Only past cutoffs whose outcome window ended on or before 'cutoff'."""
        if self.census:
            yrs = [int(y) for y in self.years]
            parts = [self.table(s, horizon) for i, s in enumerate(yrs[:-1]) if yrs[i + 1] <= cutoff]
        else:
            first = int(self.years[0]) + int(self.cfg.get("smooth_years", 3)) - 1
            parts = [self.table(s, horizon) for s in range(first, cutoff - horizon + 1)]
        parts = [p for p in parts if len(p)]
        if not parts:
            return pd.DataFrame()
        tr = pd.concat(parts, ignore_index=True)
        assert (tr["cutoff"] + tr["horizon"] <= cutoff).all(), "leakage: training label after cutoff"
        if len(tr) > max_rows:
            tr = tr.sample(max_rows, random_state=seed)
        return tr


def ml_settings(cfg: dict, train: pd.DataFrame, seed: int) -> tuple[dict, dict]:
    """Gradient boosting settings for one cutoff: fixed (ml_params) or safely self-tuned on past years only."""
    base = dict(cfg.get("ml_params") or {})
    t = cfg.get("ml_tuning") or {}
    if not t.get("enabled", False) or not len(train):
        return base, {"tuned": False, "reason": "tuning off" if not t.get("enabled", False) else "no training rows"}
    return tune_params(train, seed, base, list(t.get("grid") or []))


def run_group(name: str, g: GroupData, cfg: dict, clients: dict, out_dir: Path, manifest) -> tuple[pd.DataFrame, pd.DataFrame]:
    bt = cfg["backtest"]
    seed = int(cfg["seed"])
    H = int(bt["horizon"])
    k = int(bt.get("precision_k", 10))
    last = int(g.years[-1])
    cutoffs = g.cutoffs(bt)
    primary = g.primary(bt)
    # method C always runs at the group's main year (plan 1.2: H2 and H3 for every group), plus any extra years listed
    llm_cutoffs = set(int(c) for c in bt.get("llm_cutoffs", [])) | {primary}
    llm_k = int(bt.get("llm_top_k", 25))
    llm_max_places = int(bt.get("llm_max_places", 10_000))
    rows = []
    preds_primary = None
    last_preds = None
    for c in cutoffs:
        tab = g.table(c, H)
        h = int(tab["horizon"].iloc[0]) if g.census and len(tab) else min(H, last - c)
        if tab.empty or tab["label"].isna().all():
            continue
        scores = {"R_random": score_random(tab, seed + c), "A_density": score_density(tab)}
        tr = g.train_set(c, h, int(bt.get("ml_max_train_rows", 400_000)), seed)
        params, tune_audit = ml_settings(cfg, tr, seed)
        ml = MLModel(seed, params).fit(tr) if len(tr) else MLModel(seed)
        scores["B_ml"] = ml.score(tab)
        if bt.get("extra_baselines", True) and len(tr):
            scores["B1_logit"] = SklearnModel("logit", seed).fit(tr).score(tab)
            scores["B2_forest"] = SklearnModel("rf", seed).fit(tr).score(tab)
        use_llm = bool(clients) and c in llm_cutoffs
        base = scores["B_ml"] if ml.fitted else scores["A_density"]
        def _run_model(model, client):
            llm_scores = np.full(len(tab), np.nan)
            audit_path = out_dir / f"llm_rerank_audit_{name}_{c_name(model)}.jsonl"
            for j, (pid, idx) in enumerate(tab.groupby("place_id").indices.items()):
                if j >= llm_max_places:
                    break
                sub = tab.iloc[idx]
                ctx = {"diversity": int(sub["diversity"].iloc[0]),
                       "eci": None if np.isnan(sub["eci"].iloc[0]) else round(float(sub["eci"].iloc[0]), 3)}
                new, audit = rerank_place(client, sub, base[idx], llm_k, seed + j, ctx)
                llm_scores[idx] = new
                with open(audit_path, "a") as f:
                    f.write(json.dumps({"group": name, "cutoff": c, "model": model, "place_hidden_index": j, **audit}, default=str) + "\n")
            return llm_scores

        todo = list(clients.items()) if use_llm else []
        if todo and os.environ.get("ROF_LLM_PARALLEL_MODELS") == "1" and len(todo) > 1:
            # each model has its own server and its own audit file; the results do not depend on the order
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(len(todo)) as ex:
                futs = {model: ex.submit(_run_model, model, client) for model, client in todo}
            for model, _ in todo:
                scores[c_name(model)] = futs[model].result()
        else:
            for model, client in todo:
                scores[c_name(model)] = _run_model(model, client)
        for pid, idx in tab.groupby("place_id").indices.items():
            y = tab["label"].to_numpy()[idx]
            for mth, s in scores.items():
                m = place_metrics(y, s[idx], k)
                rows.append({"group": name, "cutoff": c, "horizon": h, "is_primary": c == primary, "method": mth,
                             "place_id": pid, **m})
        last_preds = tab[["place_id", "activity_id", "cutoff", "horizon", "label", "density"]].copy()
        for mth, s in scores.items():
            last_preds[f"score_{mth}"] = s
        if c == primary:
            preds_primary = tab[["place_id", "activity_id", "cutoff", "horizon", "label", "density"]].copy()
            for mth, s in scores.items():
                preds_primary[f"score_{mth}"] = s
        log.info("%s cutoff %s horizon %s: %d candidates, ML trained=%s, LLM=%s", name, c, h, len(tab), ml.fitted, use_llm)
        manifest.stage("backtest_cutoff", group=name, cutoff=c, horizon=h, candidates=int(len(tab)),
                       ml_trained=ml.fitted, ml_train_cutoffs=ml.train_cutoffs, llm=use_llm, ml_tuning=tune_audit)
    res = pd.DataFrame(rows)
    if preds_primary is not None:
        p = out_dir / f"predictions_primary_{name}.csv"
        preds_primary.to_csv(p, index=False)
        manifest.add_output(f"predictions_primary_{name}", p)
    # the flat-score check needs one year of scores: the main year, or the latest tested year (exploratory runs)
    return res, preds_primary if preds_primary is not None else last_preds


def compare(results: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Preregistered tests at the primary cutoff, plus a secondary pooled test over all cutoffs."""
    bt = cfg["backtest"]
    seed = int(cfg["seed"])
    n_boot = int(bt.get("n_bootstrap", 10_000))
    c_methods = sorted(m for m in results["method"].unique() if m.startswith("C_"))
    pairs = [("A_density", "B_ml")] + [(a, cm) for cm in c_methods for a in ("B_ml", "A_density")]
    out = []
    prim = results["is_primary"].astype(bool) if "is_primary" in results else results["cutoff"] == int(bt["primary_cutoff"])
    for analysis, sub in [("primary", results[prim]),
                          ("pooled_all_cutoffs", results)]:
        for metric in bt.get("metrics", ["auc", "ap", "p_at_10"]):
            for grp in sorted(sub["group"].unique()):
                # one row per (place, cutoff); a pair is compared only on years where BOTH methods have a score,
                # so methods that start later (B needs past years to learn from) are not compared on other years
                wide = sub[sub["group"] == grp].pivot_table(index=["place_id", "cutoff"], columns="method", values=metric)
                for a, b in pairs:
                    if a not in wide or b not in wide:
                        continue
                    both = wide[[a, b]].dropna().groupby(level="place_id").mean()
                    r = paired_compare(both[a].to_numpy(), both[b].to_numpy(), n_boot, seed)
                    out.append({"analysis": analysis, "group": grp, "metric": metric, "method_a": a, "method_b": b, **r})
    df = pd.DataFrame(out)
    if df.empty:
        return df
    # Holm correction within each (analysis, metric) family. Confirmatory family = primary analysis, AUC.
    parts = [add_holm(g) for _, g in df.groupby(["analysis", "metric"])]
    return pd.concat(parts, ignore_index=True)
