# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Ask-anything assistant for the web app. It answers from the computed results only and checks every number."""
from __future__ import annotations

import difflib
import json

import pandas as pd

from .llm_client import LLMUnavailable
from .numcheck import check_numbers

SYSTEM = (
    "You are the Regional Opportunity Finder assistant. Answer in plain, simple English for a non-expert. "
    "Use ONLY the facts provided; cite fact ids like [F3]. If the facts do not answer the question, say "
    "clearly what is missing instead of guessing. Never invent numbers. Explain that results are chances, "
    "not promises, when giving advice. If a fact carries a SAFETY WARNING, always repeat that warning. "
    "Never give advice on making weapons, explosives or other means of harming people."
)


def find_places(question: str, opps: pd.DataFrame, limit: int = 3) -> list[str]:
    q = question.lower()
    names = opps.drop_duplicates("place_id")[["place_id", "place_name", "continent"]]
    hits = [r.place_id for r in names.itertuples() if str(r.place_name).lower().split(" (")[0] in q
            or f" {str(r.place_id).lower()} " in f" {q} "]
    if not hits:
        words = [w for w in q.replace("?", " ").split() if len(w) > 3]
        cands = {str(n).lower().split(" (")[0]: pid for pid, n in zip(names["place_id"], names["place_name"])}
        for w in words:
            m = difflib.get_close_matches(w, list(cands), n=1, cutoff=0.85)
            if m:
                hits.append(cands[m[0]])
    return list(dict.fromkeys(hits))[:limit]


def build_facts(question: str, opps: pd.DataFrame, strengths: pd.DataFrame, results: pd.DataFrame,
                primary: int, place_ids: list[str] | None = None) -> list[dict]:
    pids = place_ids or find_places(question, opps)
    facts = []

    def add(text, value=None):
        facts.append({"id": f"F{len(facts) + 1}", "fact": text, "value": value})

    for pid in pids:
        o = opps[opps["place_id"] == pid].sort_values(["group", "rank"])
        if o.empty:
            continue
        pname = o["place_name"].iloc[0]
        add(f"{pname} is in {o['parent_id'].iloc[0]}, continent {o['continent'].iloc[0]}; data up to {int(o['data_year'].max())}")
        for _, r in o.head(20).iterrows():
            chance = None if pd.isna(r["ml_prob"]) else round(float(r["ml_prob"]) * 100, 1)
            add(f"{pname} {r['group']} opportunity rank {int(r['rank'])}: {r['activity_name']}; chance % = {chance}; "
                f"relatedness = {r['density']:.2f}; world growth %/yr = {r['growth_pct_per_year']:.1f}; complexity = {r['pci']:.2f}; "
                f"linked strengths: {r['related_strengths']}"
                + (f"; SAFETY WARNING: {r['safety_warning']}" if r.get("safety_level", 3) == 2 else ""), chance)
        s = strengths[strengths["place_id"] == pid].sort_values(["group", "rank"])
        for _, r in s.head(10).iterrows():
            add(f"{pname} current strength ({r['group']}): {r['activity_name']}, RCA = {r['rca']:.2f}", round(float(r["rca"]), 2))
    if not results.empty:
        prim = results[results["cutoff"] == primary].groupby(["group", "method"])[["auc", "p_at_10"]].mean().reset_index()
        for _, r in prim.iterrows():
            add(f"History test {primary}, {r['group']}, method {r['method']}: AUC = {r['auc']:.3f}, top-10 hit rate = {r['p_at_10']:.3f}",
                round(float(r["auc"]), 3))
    if not pids:
        top = opps[opps["rank"] == 1].groupby("activity_name").size().sort_values(ascending=False).head(10)
        for name, n in top.items():
            add(f"{name} is the number 1 opportunity for {int(n)} places", int(n))
    return facts


def answer(client, question: str, facts: list[dict], history: list[dict] | None = None) -> dict:
    """Returns {'text', 'check', 'mode'}. Falls back to a plain facts list when no model is configured."""
    if client is None or not client.enabled:
        lines = [f"[{f['id']}] {f['fact']}" for f in facts[:25]]
        return {"mode": "facts_only", "text": "No AI model is connected, so here are the most relevant checked facts:\n\n" + "\n".join(lines),
                "check": {"passed": True, "unmatched": [], "matched": []}}
    hist = "\n".join(f"{m['role']}: {m['content']}" for m in (history or [])[-6:])
    user = f"Earlier conversation:\n{hist}\n\nFacts:\n{json.dumps(facts)}\n\nQuestion: {question}"
    try:
        text = client.chat(SYSTEM, user)
    except LLMUnavailable as e:
        return {"mode": "error", "text": f"The AI model could not be reached: {e}", "check": {"passed": True, "unmatched": [], "matched": []}}
    numeric = [{"value": f["value"]} for f in facts if f.get("value") is not None]
    # numbers written inside the fact sentences also count as checked
    import re
    for f in facts:
        for n in re.findall(r"-?\d+(?:\.\d+)?", f["fact"]):
            numeric.append({"value": float(n)})
    chk = check_numbers(text, numeric)
    if not chk["passed"]:
        retry = client.chat(SYSTEM, user + f"\n\nYour previous answer used numbers not in the facts: {chk['unmatched']}. Rewrite without them.")
        chk2 = check_numbers(retry, numeric)
        if chk2["passed"]:
            return {"mode": "llm_checked", "text": retry, "check": chk2}
        return {"mode": "llm_unverified", "text": retry, "check": chk2}
    return {"mode": "llm_checked", "text": text, "check": chk}
