# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Synthetic demo data with a known hidden structure (capabilities).

Used only to test the pipeline end to end without downloads. Every name carries the tag
"(synthetic)". Never read results on this data as facts about real places.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .geo import INDIAN_STATES

DEMO_COUNTRIES = {
    "Africa": ["NGA", "KEN", "ZAF", "EGY", "ETH", "GHA", "MAR", "TZA", "CIV", "SEN"],
    "Asia": ["IND", "CHN", "JPN", "KOR", "IDN", "VNM", "THA", "BGD", "PAK", "MYS", "PHL", "SAU", "TUR"],
    "Europe": ["GBR", "DEU", "FRA", "ITA", "ESP", "POL", "NLD", "SWE", "ROU", "CZE", "PRT", "UKR"],
    "North America": ["USA", "CAN", "MEX", "GTM", "CRI", "PAN"],
    "South America": ["BRA", "ARG", "CHL", "COL", "PER", "ECU"],
    "Oceania": ["AUS", "NZL", "PNG", "FJI"],
}


def _names(prefix: str, n: int) -> list[str]:
    return [f"{prefix} {i:03d}" for i in range(n)]


def generate(seed: int = 20261028, years=(2000, 2024), n_products: int = 120, n_industries: int = 60,
             n_capabilities: int = 40) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    countries = [(iso, cont) for cont, lst in DEMO_COUNTRIES.items() for iso in lst]
    states = list(INDIAN_STATES.items())
    places = ([("country", iso, f"{iso} (synthetic)", cont, cont) for iso, cont in countries]
              + [("state", sid, f"{name} (synthetic)", "IND", "Asia") for sid, name in states])
    n_places = len(places)
    y0, y1 = years
    T = y1 - y0 + 1

    rows = []
    for outcome, n_act, prefix in [("exports", n_products, "Product"), ("employment", n_industries, "Industry")]:
        req = np.zeros((n_act, n_capabilities), dtype=bool)
        for a in range(n_act):
            k = rng.integers(2, 7)
            # activities in "families" share capabilities, which creates relatedness
            fam = rng.integers(0, 8)
            pool = np.arange(fam * 5, fam * 5 + 10) % n_capabilities
            chosen = rng.choice(np.concatenate([pool, rng.integers(0, n_capabilities, 3)]), size=k, replace=False)
            req[a, chosen] = True
        world_size = rng.lognormal(0, 1, n_act)
        caps = rng.random((n_places, n_capabilities)) < rng.uniform(0.15, 0.6, (n_places, 1))
        size = rng.lognormal(3, 1, n_places)
        growth = rng.normal(0.03, 0.02, n_places)
        act_trend = rng.normal(0.0, 0.03, n_act)
        ids = [f"{'P' if outcome == 'exports' else 'I'}{a:03d}" for a in range(n_act)]
        names = _names(prefix, n_act)
        for t in range(T):
            missing = (req[None, :, :] & ~caps[:, None, :]).sum(axis=2)
            feas = 0.12 ** missing
            val = (size[:, None] * np.exp(growth[:, None] * t) * world_size[None, :] * np.exp(act_trend[None, :] * t)
                   * feas * rng.lognormal(0, 0.35, (n_places, n_act)))
            for p, (lvl, pid, pname, parent, cont) in enumerate(places):
                for a in range(n_act):
                    if val[p, a] > 1e-4:
                        rows.append((outcome, lvl, pid, pname, parent, cont, ids[a], names[a], y0 + t,
                                     round(float(val[p, a]) * 1000, 3)))
            # capability gain: more likely for capabilities that unlock nearly-feasible activities
            near = (missing == 1).astype(float) @ req.astype(float)
            prob = 0.02 + 0.10 * (near / (near.max(axis=1, keepdims=True) + 1e-9))
            caps = caps | ((rng.random(caps.shape) < prob) & ~caps)
            loss = (rng.random(caps.shape) < 0.004) & caps
            caps = caps & ~loss
    cols = ["outcome", "place_level", "place_id", "place_name", "parent_id", "continent", "activity_id",
            "activity_name", "year", "value"]
    return pd.DataFrame(rows, columns=cols)
