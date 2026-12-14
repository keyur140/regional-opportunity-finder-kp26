# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Known-answer checks (validity gates): every scorer must pass a test where the right answer is known.

Why: a scorer can run without errors and still measure nothing. The author's earlier preregistered study
(Patel 2026, doi:10.17605/OSF.IO/AMBGF) found a public music-scoring model that returned near-identical
scores for every input and raised no error; only a known-answer test exposed it. These gates make that test
part of every run, on the study's own data, before any result is read.

Gates (all preregistered, thresholds fixed in config.yaml -> checks):
  G1 metric code      perfect scores give AUC 1, reversed scores give AUC 0, constant scores give AUC 0.5.
  G2 number checker   a correct number passes, a wrong number is caught.
  G3 planted signal   outcomes are replaced by outcomes generated from a known rule (strength set so that the best
                      possible AUC is about 0.85); A and B must reach at least 80% of the way from chance (0.5) to
                      that best possible score.
  G4 shuffled answers the real outcomes are shuffled within each place; the scores of A and B must then fall to
                      chance (0.5). If not, scores and outcomes are linked inside the evaluation code.
  G5 flat scores      a method that gives the same score to every candidate of most places is flagged.
  G6 AI known answer  the language model gets small made-up tasks with one obviously best code; it must pick
                      it far above chance. It must also not just copy its input order or the base order.
None of the gates looks at real outcomes in a way that shows how well a method predicts: G3 uses invented
labels, G4 uses shuffled labels, G5 and G6 use no labels. So they can run before the registration.
A method that fails a gate is still run and reported, labelled "uninformative"; it is never replaced.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .features import FEATURES
from .methods.baselines import MLModel, score_density
from .methods.llm_rank import rerank_place
from .numcheck import check_numbers
from .stats import place_metrics

DEFAULTS = {"enabled": True, "planted_oracle_auc": 0.85, "planted_min_share": 0.8, "shuffle_tolerance": 0.03, "flat_max_share": 0.5,
            "llm_probes": 20, "llm_probe_size": 10, "llm_min_top1": 0.8, "llm_max_copy": 0.5}

COLS = ["gate", "group", "method", "what", "measured", "expected", "passed", "meaning"]


def settings(cfg: dict) -> dict:
    return {**DEFAULTS, **(cfg.get("checks") or {})}


def _row(gate, group, method, what, value, expected, passed, meaning):
    v = None if value is None or (isinstance(value, float) and np.isnan(value)) else round(float(value), 4)
    return {"gate": gate, "group": group, "method": method, "what": what, "measured": v, "expected": expected,
            "passed": bool(passed), "meaning": meaning}


def _mean_auc(tab: pd.DataFrame, y: np.ndarray, s: np.ndarray) -> tuple[float, float, int]:
    """Mean per-place AUC (the study's own metric code), its standard error and the number of places."""
    vals = []
    for _, idx in tab.groupby("place_id").indices.items():
        a = place_metrics(y[idx], s[idx], 10)["auc"]
        if a == a:
            vals.append(a)
    if not vals:
        return float("nan"), float("nan"), 0
    v = np.array(vals)
    return float(v.mean()), float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 1 else float("nan"), len(v)


def static_checks() -> list[dict]:
    """G1 and G2: the measuring code itself, on hand-made inputs."""
    out = []
    y = np.array([0, 0, 1, 0, 1, 1, 0, 0])
    s = y + np.linspace(0, 0.1, len(y))
    for what, sc, want in [("perfect scores", s, 1.0), ("reversed scores", -s, 0.0), ("constant scores", np.zeros(len(y)), 0.5)]:
        a = place_metrics(y, sc, 3)["auc"]
        out.append(_row("G1 metric code", "all", "all", f"AUC for {what}", a, f"{want}", abs(a - want) < 1e-9,
                        "The scoring code gives the right answer on a case worked out by hand."))
    p = place_metrics(y, s, 3)["p_at_3"]
    out.append(_row("G1 metric code", "all", "all", "precision at 3 for perfect scores", p, "1.0", abs(p - 1) < 1e-9,
                    "The top-3 precision code gives the right answer on a case worked out by hand."))
    facts = [{"id": "x", "value": 12.3}, {"id": "y", "value": 4_500_000.0}]
    cases = [("correct number", "The share is 12.3 and exports are 4.5 million.", True),
             ("wrong number", "The share is 47.9.", False),
             ("one wrong among right ones", "The share is 12.3 and exports are 9.1 million.", False)]
    for what, text, want in cases:
        r = check_numbers(text, facts)["passed"]
        out.append(_row("G2 number checker", "all", "plans", what, float(r), "passes" if want else "is caught", r == want,
                        "The number checker lets true numbers through and stops invented ones."))
    return out


def _logit(tab: pd.DataFrame, rule: str) -> np.ndarray:
    """A known rule. Features are standardised within each place, because every score is judged within a place."""
    def z(c):
        g = tab.groupby("place_id")[c]
        sd = g.transform("std").replace(0, np.nan)
        return ((tab[c] - g.transform("mean")) / sd).fillna(0.0).to_numpy()
    if rule == "density":
        return z("density")
    # a mix of features that exist in every year (also in the first census), so a trained model can learn it
    return 1.0 * z("density") + 0.8 * z("rca_now") - 0.6 * z("ubiquity")


def planted_labels(tab: pd.DataFrame, seed: int, rule: str, scale: float, base: float = -2.0) -> tuple[np.ndarray, np.ndarray]:
    """Invented labels from a known rule. Returns (labels, true probabilities)."""
    rng = np.random.default_rng(seed)
    p = 1 / (1 + np.exp(-np.clip(scale * _logit(tab, rule) + base, -30, 30)))
    return (rng.random(len(tab)) < p).astype(float), p


def calibrate(tab: pd.DataFrame, seed: int, rule: str, target: float) -> float:
    """Strength of the planted signal such that the best possible mean AUC is close to 'target' (so the check is
    neither impossible nor trivial on any data set)."""
    best, best_gap = 1.0, 9.0
    for scale in [0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]:
        y, p = planted_labels(tab, seed, rule, scale)
        o = _mean_auc(tab, y, p)[0]
        if o == o and abs(o - target) < best_gap:
            best, best_gap = scale, abs(o - target)
    return best


def data_checks(name: str, g, cfg: dict, seed: int) -> list[dict]:
    """G3 and G4 on the study's own candidate table at the main year (or the latest tested year)."""
    s = settings(cfg)
    bt = cfg["backtest"]
    H = int(bt["horizon"])
    last = int(g.years[-1])
    cands = g.cutoffs(bt)
    c = int(bt["primary_cutoff"]) if int(bt["primary_cutoff"]) in cands else (cands[-1] if cands else None)
    out = []
    if c is None:
        return [_row("G3 planted signal", name, "all", "no year with outcomes", None, "-", False, "Not enough years to run the check.")]
    tab = g.table(c, H)
    if tab.empty or tab["label"].isna().all():
        return [_row("G3 planted signal", name, "all", f"no outcomes for year {c}", None, "-", False, "Not enough years to run the check.")]
    tab = tab[tab["label"].notna()].reset_index(drop=True)
    tr = g.train_set(c, min(H, last - c), int(bt.get("ml_max_train_rows", 400_000)), seed)
    tr = tr.dropna(subset=["label"]).reset_index(drop=True) if len(tr) else tr
    target, share, tol = float(s["planted_oracle_auc"]), float(s["planted_min_share"]), float(s["shuffle_tolerance"])

    def need(oracle):
        return 0.5 + share * (oracle - 0.5)

    # G3a: A must find a signal planted in density
    k = calibrate(tab, seed + 1, "density", target)
    y, p = planted_labels(tab, seed + 1, "density", k)
    oracle = _mean_auc(tab, y, p)[0]
    a = _mean_auc(tab, y, score_density(tab))[0]
    out.append(_row("G3 planted signal", name, "A_density",
                    f"mean AUC on invented outcomes made from density (year {c}; best possible {oracle:.3f})",
                    a, f">= {need(oracle):.3f}", a >= need(oracle),
                    "The outcomes, candidates and metric are wired correctly: a known signal is found."))
    # G3b: B must learn a planted mix of features from past years and find it in the test year
    if len(tr):
        k = calibrate(tab, seed + 3, "mix", target)
        ytr, _ = planted_labels(tr, seed + 2, "mix", k)
        yte, pte = planted_labels(tab, seed + 3, "mix", k)
        m = MLModel(seed).fit(tr.assign(label=ytr))
        b = _mean_auc(tab, yte, m.score(tab))[0] if m.fitted else float("nan")
        oracle = _mean_auc(tab, yte, pte)[0]
        out.append(_row("G3 planted signal", name, "B_ml",
                        f"mean AUC after training on invented past outcomes (year {c}; best possible {oracle:.3f})",
                        b, f">= {need(oracle):.3f}", b == b and b >= need(oracle),
                        "The training code can learn a known pattern from past years and apply it to a new year."))
    # G4: real scores, outcomes shuffled within each place -> chance. Catches scores and outcomes being matched
    # by position or leaking into each other inside the evaluation.
    rng = np.random.default_rng(seed + 4)
    ys = tab["label"].to_numpy().copy()
    for _, idx in tab.groupby("place_id").indices.items():
        ys[idx] = rng.permutation(ys[idx])
    scorers = [("A_density", score_density(tab))]
    if len(tr):
        m = MLModel(seed).fit(tr)
        if m.fitted:
            scorers.append(("B_ml", m.score(tab)))
    for mth, sc in scorers:
        a, se, n = _mean_auc(tab, ys, sc)
        lim = max(tol, 3 * se) if se == se else tol
        out.append(_row("G4 shuffled answers", name, mth, f"mean AUC with the real outcomes shuffled within each place ({n} places)",
                        a, f"0.5 ± {lim:.3f}", abs(a - 0.5) <= lim,
                        "With the link between score and outcome broken, the score must drop to chance."))
    return out


def flat_checks(name: str, preds: pd.DataFrame | None, cfg: dict, k: int) -> list[dict]:
    """G5 (and the copy part of G6): uses scores only, no outcomes."""
    s = settings(cfg)
    out = []
    if preds is None or preds.empty:
        return out
    groups = preds.groupby("place_id").indices
    for col in [c for c in preds.columns if c.startswith("score_")]:
        mth = col[len("score_"):]
        v = preds[col].to_numpy()
        flat = [np.unique(v[idx][~np.isnan(v[idx])]).size <= 1 for idx in groups.values() if (~np.isnan(v[idx])).any()]
        if not flat:
            continue
        share = float(np.mean(flat))
        out.append(_row("G5 flat scores", name, mth, "share of places where every candidate gets the same score",
                        share, f"<= {s['flat_max_share']}", share <= float(s["flat_max_share"]),
                        "A method that gives everything the same score is not measuring anything."))
        if mth.startswith("C_") and "score_B_ml" in preds:
            base = preds["score_B_ml"].to_numpy()
            same = []
            for idx in groups.values():
                kk = min(k, len(idx))
                same.append(np.array_equal(np.argsort(-np.nan_to_num(base[idx], nan=-1), kind="mergesort")[:kk],
                                           np.argsort(-v[idx], kind="mergesort")[:kk]))
            share = float(np.mean(same))
            out.append(_row("G6 AI known answer", name, mth, f"share of places where the AI kept method B's top {k} unchanged",
                            share, f"<= 0.95", share <= 0.95,
                            "If the AI never changes the order, it adds nothing; it is reported as uninformative."))
    return out


def _probe(rng: np.random.Generator, n: int) -> tuple[pd.DataFrame, int]:
    """A made-up place with one clearly best candidate. The statistical model's score is equal for all, so only
    reading the numbers finds the answer."""
    best = int(rng.integers(n))
    d = pd.DataFrame({"density": rng.uniform(0.05, 0.25, n), "rca_now": rng.uniform(0.0, 0.2, n),
                      "rca_trend": rng.uniform(-0.1, 0.0, n), "pci": rng.normal(0, 1, n),
                      "activity_growth": rng.uniform(-0.1, 0.0, n), "ubiquity": rng.integers(20, 60, n)})
    d.loc[best, ["density", "rca_now", "rca_trend", "activity_growth"]] = [0.9, 0.45, 0.4, 0.15]
    for f in FEATURES:
        if f not in d:
            d[f] = 0.0
    return d, best


def llm_checks(clients: dict, cfg: dict, seed: int, name_of) -> list[dict]:
    """G6: the language model must pick the obviously best code far above chance, and must not copy its input."""
    s = settings(cfg)
    out = []
    n, size = int(s["llm_probes"]), int(s["llm_probe_size"])
    for model, client in clients.items():
        rng = np.random.default_rng(seed + 99)
        hits, copies, fails = 0, 0, 0
        for i in range(n):
            rows, best = _probe(rng, size)
            base = np.full(size, 0.5)
            new, audit = rerank_place(client, rows, base, size, seed + 1000 + i, {"diversity": 50, "eci": 0.0})
            top = int(np.argmax(new))
            shown = list(audit["codes"].keys())
            ok_status = audit.get("status") == "ok"
            fails += not ok_status
            copies += ok_status and audit.get("final_order") == shown
            hits += ok_status and top == best
        mth = name_of(model)
        out.append(_row("G6 AI known answer", "probe", mth, f"share of {n} made-up tasks where the AI picked the obviously best code (chance {1 / size:.2f})",
                        hits / n, f">= {s['llm_min_top1']}", hits / n >= float(s["llm_min_top1"]),
                        "The AI reads the numbers it is given and can find a clear answer."))
        out.append(_row("G6 AI known answer", "probe", mth, "share of made-up tasks where the AI just repeated the order it was shown",
                        copies / n, f"<= {s['llm_max_copy']}", copies / n <= float(s["llm_max_copy"]),
                        "An AI that only echoes its input is not ranking anything."))
        out.append(_row("G6 AI known answer", "probe", mth, "share of made-up tasks with no valid AI answer",
                        fails / n, "<= 0.2", fails / n <= 0.2, "The AI answers in the required format."))
    return out


def gate_status(checks: pd.DataFrame) -> dict:
    """method or group|method -> 'passed' or 'uninformative (failed: ...)'. Failures of G1 apply to every method."""
    st: dict = {}
    if checks is None or checks.empty:
        return st
    global_fail = checks[(checks["method"] == "all") & ~checks["passed"]]
    for _, r in checks[~checks["passed"]].iterrows():
        key = r["method"] if r["group"] in ("probe", "all") else f"{r['group']}|{r['method']}"
        st.setdefault(key, set()).add(r["gate"])
    if len(global_fail):
        st["*"] = set(global_fail["gate"])
    return {k: "uninformative (failed: " + ", ".join(sorted(v)) + ")" for k, v in st.items()}


def status_for(st: dict, group: str, method: str) -> str:
    for key in ("*", method, f"{group}|{method}"):
        if key in st:
            return st[key]
    return "passed"


def to_md(checks: pd.DataFrame) -> str:
    t = ("# Known-answer checks\n\nEvery scorer in this study must pass a test where the right answer is already known, "
         "before its results are read. A clean run with no errors does not prove a scorer works.\n\n")
    if checks.empty:
        return t + "No checks were run (checks.enabled is false).\n"
    n_fail = int((~checks["passed"]).sum())
    t += (f"**Result: all {len(checks)} checks passed.**\n\n" if n_fail == 0 else
          f"**Result: {n_fail} of {len(checks)} checks FAILED.** Methods that failed are still reported, labelled "
          "\"uninformative\", and are not replaced.\n\n")
    t += "| gate | group | method | what was tested | measured | expected | result |\n|---|---|---|---|---|---|---|\n"
    for _, r in checks.iterrows():
        t += (f"| {r['gate']} | {r['group']} | {r['method']} | {r['what']} | {'' if r['measured'] is None or r['measured'] != r['measured'] else r['measured']} | "
              f"{r['expected']} | {'pass' if r['passed'] else '**FAIL**'} |\n")
    t += ("\n## What each gate means\n\n"
          "- **G1 metric code:** the scoring code gives the right answer on cases worked out by hand.\n"
          "- **G2 number checker:** true numbers pass, invented numbers are caught.\n"
          "- **G3 planted signal:** the real outcomes are replaced by invented ones made from a known rule, set so that "
          "the best possible AUC is about 0.85; each method must get at least 80% of the way from chance (0.5) to that "
          "best possible score. These invented outcomes say nothing about real places.\n"
          "- **G4 shuffled answers:** the real outcomes are shuffled within each place, so no method can do better than "
          "chance (0.5). Anything else would mean scores and outcomes are linked inside the evaluation code.\n"
          "- **G5 flat scores:** a method that gives every candidate the same score is not measuring anything.\n"
          "- **G6 AI known answer:** the language model gets small made-up tasks with one obviously best answer, and must "
          "find it far above chance without just repeating the order it was shown.\n\n"
          "None of these checks shows how well a method predicts real outcomes, so they can be run before the study "
          "is registered. Why these checks exist: Patel (2026), doi:10.17605/OSF.IO/AMBGF, section 4.7.\n")
    return t
