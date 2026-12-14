# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Forward-looking opportunities from the latest data, with facts, fingerprints and plain-language plans."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from .complexity import proximity
from .features import place_profile
from .hashing import sha256_record
from .llm_client import LLMUnavailable
from .methods.baselines import MLModel
from .methods.llm_rank import rerank_place
from .numcheck import check_numbers
from .safety import SafetyPolicy


def forecast_group(name: str, g, cfg: dict, client, manifest,
                   policy: SafetyPolicy | None = None) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Returns (opportunities: top N per place with facts, strengths: top current activities per place,
    exclusions: every level 1 candidate held back by the safety policy, with its score).

    Scores are never changed by the safety policy. Level 1 activities are removed from what is shown
    (and logged); level 2 keep their rank and get a warning."""
    policy = policy or SafetyPolicy.empty()
    bt = cfg["backtest"]
    seed = int(cfg["seed"])
    H = int(bt["horizon"])
    N = int(cfg["report"].get("top_n", 10))
    last = int(g.years[-1])
    tab = g.table(last, H).copy()
    tr = g.train_set(last, H, int(bt.get("ml_max_train_rows", 400_000)), seed)
    from .backtest import ml_settings
    params, tune_audit = ml_settings(cfg, tr, seed)
    ml = MLModel(seed, params).fit(tr) if len(tr) else MLModel(seed)
    tab["ml_prob"] = ml.score(tab)
    base = tab["ml_prob"].to_numpy() if ml.fitted else tab["density"].to_numpy()
    tab["final_score"] = base
    tab["method_used"] = "B_ml" if ml.fitted else "A_density"
    if client is not None and client.enabled and cfg["llm"].get("use_for_forecast", True):
        for j, (pid, idx) in enumerate(tab.groupby("place_id").indices.items()):
            sub = tab.iloc[idx]
            ctx = {"diversity": int(sub["diversity"].iloc[0]), "eci": None}
            new, _ = rerank_place(client, sub, base[idx], int(bt.get("llm_top_k", 25)), seed + j, ctx)
            tab.iloc[idx, tab.columns.get_loc("final_score")] = new
        tab["method_used"] = "C_" + str(client.model)
    if cfg.get("run_type", "confirmatory") == "exploratory":
        # validation scores here come from recent years that belong to the registered tests: not recorded
        tune_audit = {k: v for k, v in tune_audit.items() if k not in ("scores", "best_validation_auc")}
        tune_audit["note"] = "validation scores withheld in exploratory runs (they use years kept for the registered tests)"
    manifest.stage("forecast", group=name, cutoff=last, horizon=H, ml_trained=ml.fitted, candidates=int(len(tab)),
                   ml_tuning=tune_audit)

    prof = place_profile(g.years, g.places, g.acts, g.X, last, cfg["features"])
    phi = proximity(prof["M"])
    pidx = {p: i for i, p in enumerate(g.places)}
    aidx = {a: i for i, a in enumerate(g.acts)}
    names = g.df.drop_duplicates("activity_id").set_index("activity_id")["activity_name"].to_dict()
    pnames = g.df.drop_duplicates("place_id").set_index("place_id")[["place_name", "parent_id", "continent"]]

    # rank among ALL candidates (what the science says), then apply the safety policy to what is shown
    tab["rank_all"] = tab.groupby("place_id")["final_score"].rank(ascending=False, method="first").astype(int)
    tab = pd.concat([tab, policy.classify(tab)], axis=1)
    held = tab[tab["safety_level"] == 1]
    exclusions = pd.DataFrame({
        "group": name, "place_id": held["place_id"], "activity_id": held["activity_id"],
        "activity_name": held["activity_id"].map(names), "data_year": last, "final_score": held["final_score"],
        "rank_if_shown": held["rank_all"], "would_be_in_top_n": held["rank_all"] <= N,
        "safety_rule": held["safety_rule"], "safety_label": held["safety_label"], "safety_source": held["safety_source"],
        "policy_version": policy.version}).sort_values(["place_id", "rank_if_shown"]).reset_index(drop=True)
    shown = tab[tab["safety_level"] != 1].copy()
    shown["rank"] = shown.groupby("place_id")["final_score"].rank(ascending=False, method="first").astype(int)
    top = shown[shown["rank"] <= N].sort_values(["place_id", "rank"]).copy()
    manifest.stage("safety_policy", group=name, policy_version=policy.version, held_back_level1=int(len(held)),
                   held_back_in_top_n=int(exclusions["would_be_in_top_n"].sum()),
                   shown_with_warning=int((top["safety_level"] == 2).sum()))
    world = g.X[-1].sum(axis=0)
    rel_list, facts_hash = [], []
    for _, r in top.iterrows():
        pi, ai = pidx[r["place_id"]], aidx[r["activity_id"]]
        strong = np.nonzero(prof["M"][pi])[0]
        best = strong[np.argsort(-phi[ai, strong])][:3] if len(strong) else []
        rel_list.append("; ".join(f"{names.get(g.acts[b], g.acts[b])} (link {phi[ai, b]:.2f})" for b in best))
    top["related_strengths"] = rel_list
    top["activity_name"] = top["activity_id"].map(names)
    top["place_name"] = top["place_id"].map(pnames["place_name"])
    top["parent_id"] = top["place_id"].map(pnames["parent_id"])
    top["continent"] = top["place_id"].map(pnames["continent"])
    top["world_size"] = top["activity_id"].map(lambda a: float(world[aidx[a]]))
    top["growth_pct_per_year"] = (np.exp(top["activity_growth"]) - 1) * 100
    top["data_year"] = last
    top["group"] = name
    for _, r in top.iterrows():
        rec = {k: (None if isinstance(v, float) and np.isnan(v) else v) for k, v in r[[
            "group", "place_id", "activity_id", "data_year", "density", "rca_now", "pci", "ml_prob",
            "value_now", "world_size", "growth_pct_per_year", "rank_all", "safety_level", "safety_rule"]].to_dict().items()}
        facts_hash.append(sha256_record(rec))
    top["fact_sha256"] = facts_hash

    # current strengths
    srows = []
    for p, i in pidx.items():
        order = np.argsort(-prof["values"][i] * prof["M"][i])[:N]
        for rnk, a in enumerate(order, 1):
            if not prof["M"][i, a]:
                continue
            srows.append({"group": name, "place_id": p, "rank": rnk, "activity_id": g.acts[a],
                          "activity_name": names.get(g.acts[a]), "value_now": float(prof["values"][i, a]),
                          "rca": float(prof["rca"][i, a]), "eci": float(prof["eci"][i]) if not np.isnan(prof["eci"][i]) else None,
                          "diversity": int(prof["M"][i].sum()), "total_value": float(prof["total"][i]), "data_year": last})
    strengths = pd.DataFrame(srows)
    return top.reset_index(drop=True), strengths, exclusions


def facts_for(row: pd.Series) -> list[dict]:
    keys = {"chance_pct": row.get("ml_prob", np.nan) * 100 if pd.notna(row.get("ml_prob")) else None,
            "relatedness_density": row["density"], "current_rca": row["rca_now"], "complexity_pci": row["pci"],
            "current_value": row["value_now"], "world_market_size": row["world_size"],
            "world_growth_pct_per_year": row["growth_pct_per_year"], "rank": row["rank"], "data_year": row["data_year"]}
    return [{"id": f"F{i + 1}", "name": k, "value": (round(float(v), 4) if v is not None and v == v else None)}
            for i, (k, v) in enumerate(keys.items())]


def money(v: float, unit: str) -> str:
    if unit == "employees":
        return f"{v:,.0f} employees"
    for div, suf in [(1e12, " trillion"), (1e9, " billion"), (1e6, " million"), (1e3, " thousand")]:
        if abs(v) >= div:
            return f"USD {v / div:,.2f}{suf}"
    return f"USD {v:,.0f}"


def warning_line(row: pd.Series) -> str:
    """The safety warning for a level 2 opportunity. Added by code, never by the AI, so it cannot be dropped."""
    if int(row.get("safety_level", 3) or 3) != 2:
        return ""
    return (f"**Warning ({row['safety_label']}):** {row['safety_warning']} "
            f"_Source: {row['safety_source']}. Rule {row['safety_rule']}; the rank above is unchanged by this warning._")


def template_plan(row: pd.Series, outcome: str, track_record: dict | None) -> str:
    unit = "employees" if outcome == "employment" else "usd"
    name, place = row["activity_name"], row["place_name"]
    chance = row.get("ml_prob")
    parts = [f"**{int(row['rank'])}. {name}**"]
    s = f"{place} does not yet have a strong position in {name} (its current strength score, RCA, is {row['rca_now']:.2f}; 1.00 or more means strong)."
    parts.append(s)
    parts.append(f"It fits because it is linked to things {place} already does well: {row['related_strengths'] or 'no strong links found'}. "
                 f"Its relatedness score is {row['density']:.2f} on a 0 to 1 scale.")
    if chance is not None and chance == chance:
        parts.append(f"Based on what happened to similar places in the past, the model gives a {chance * 100:.1f}% chance that {place} becomes strong in it within the next few years.")
    what = "Worldwide (in this data) it employs about" if outcome == "employment" else "The world market is about"
    parts.append(f"{what} {money(row['world_size'], unit)} and grew about {row['growth_pct_per_year']:.1f}% per year recently.")
    pci = row["pci"]
    if pci == pci:
        level = "more complex than average (usually better paid, harder to copy)" if pci > 0.5 else (
            "less complex than average (easier to start, usually lower paid)" if pci < -0.5 else "of average complexity")
        parts.append(f"It is {level}; its complexity score is {pci:.2f}.")
    steps = ["map the firms and skills already working in the related activities above",
             "talk to those firms about what blocks them from moving into this activity (skills, machines, standards, finance)"]
    if pci == pci and pci > 0.5:
        steps.append("start a training or university programme for the specific skills needed")
    if row["growth_pct_per_year"] > 3:
        steps.append("use export promotion and trade fairs, since world demand is growing")
    steps.append("track the strength score (RCA) every year to see if the plan is working")
    parts.append("First steps: " + "; ".join(steps) + ".")
    if track_record:
        parts.append(f"How reliable is this? In the history test for this kind of place, about "
                     f"{track_record['p_at_10'] * 100:.0f}% of the top 10 suggestions really became strong.")
    return " ".join(parts)


PLAN_SYSTEM = ("You write short, plain-language development plans for government officials. Use ONLY the facts "
               "given; copy numbers exactly as given (you may round to 1 decimal). Do not invent any other number. "
               "Do not promise success. About 120 words.")


def llm_plan(client, row: pd.Series, outcome: str, fallback: str) -> tuple[str, dict]:
    facts = facts_for(row)
    user = (f"Place: {row['place_name']}. Activity: {row['activity_name']} ({outcome}). "
            f"Related existing strengths: {row['related_strengths']}.\nFacts: {json.dumps(facts)}\n"
            "Write: why it fits, the market, first steps, risks.")
    audit = {"status": "template"}
    if client is None or not client.enabled:
        return fallback, audit
    msg = user
    for attempt in range(2):
        try:
            text = client.chat(PLAN_SYSTEM, msg)
        except LLMUnavailable as e:
            audit = {"status": f"template (model unavailable: {e})"}
            return fallback, audit
        chk = check_numbers(text, facts)
        if chk["passed"]:
            return text, {"status": "llm_checked", "attempt": attempt + 1, "numbers": chk["matched"]}
        msg = user + f"\nYour last answer used numbers not in the facts: {chk['unmatched']}. Remove them."
        audit = {"status": "template (number check failed)", "unmatched": chk["unmatched"]}
    return fallback, audit
