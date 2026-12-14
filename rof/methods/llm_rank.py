# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Method C: language model re-ranks the top candidates using ONLY computed facts.

Leakage guard: in the history test, place and product names are hidden (codes only) and the candidates are
shown in a random order, so the model cannot use what it remembers about real history after the cutoff.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from ..llm_client import LLMClient, LLMUnavailable

SYSTEM = (
    "You are an economic development analyst. You rank which new activities a place is most likely to "
    "develop a comparative advantage in within the next few years. Use ONLY the numbers given. "
    "Key ideas: higher 'density' (how related the activity is to what the place already does well) usually "
    "means higher chance; rising 'rca_trend' and 'activity_growth' help; 'ml_prob' is a statistical model's "
    "estimate. Reply with JSON only: {\"ranking\": [codes from most to least likely]}."
)

SHOW = ["density", "rca_now", "rca_trend", "pci", "activity_growth", "ubiquity", "ml_prob"]


def rerank_place(client: LLMClient, rows: pd.DataFrame, base_score: np.ndarray, k: int, seed: int,
                 place_context: dict) -> tuple[np.ndarray, dict]:
    """Returns new scores for all rows of one place plus an audit record."""
    n = len(rows)
    order = np.argsort(-np.nan_to_num(base_score, nan=-1.0), kind="mergesort")
    top = order[: min(k, n)]
    rng = np.random.default_rng(seed)
    shown = rng.permutation(top)
    codes = {f"A{i + 1:02d}": int(idx) for i, idx in enumerate(shown)}
    tab = rows.iloc[shown][SHOW[:-1]].copy()
    tab["ml_prob"] = base_score[shown]
    tab.insert(0, "code", list(codes.keys()))
    payload = tab.round(3).to_dict(orient="records")
    user = (f"Place (anonymised): diversity={place_context.get('diversity')}, eci={place_context.get('eci')}.\n"
            f"Candidates:\n{json.dumps(payload)}\nRank all {len(codes)} codes.")
    audit = {"codes": codes, "status": "ok"}
    new = np.nan_to_num(base_score, nan=-1.0).astype(float).copy()
    try:
        resp = client.chat(SYSTEM, user, json_mode=True)
        ranking = json.loads(resp).get("ranking", [])
        ranking = [c for c in ranking if c in codes]
        seen = []
        for c in ranking:
            if c not in seen:
                seen.append(c)
        # codes the model left out keep the base order, after the ones it ranked
        rest = [c for c in sorted(codes, key=lambda c: -base_score[codes[c]]) if c not in seen]
        final = seen + rest
        audit["n_ranked_by_model"] = len(seen)
    except (LLMUnavailable, json.JSONDecodeError, AttributeError, TypeError) as e:
        audit["status"] = f"fallback: {e}"
        final = sorted(codes, key=lambda c: -base_score[codes[c]])
    for r, c in enumerate(final):
        new[codes[c]] = 10.0 + (len(final) - r)  # above every base score (which is <= 1)
    audit["final_order"] = final
    return new, audit
