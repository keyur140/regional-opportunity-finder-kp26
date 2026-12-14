# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Build the candidate set, features and outcome labels for one cutoff year (no look-ahead)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .complexity import density, eci_pci, proximity, rca

FEATURES = ["density", "rca_now", "rca_trend", "pci", "eci", "log_place_size", "log_activity_size",
            "activity_growth", "diversity", "ubiquity"]


def cutoff_table(years, places, acts, X, cutoff: int, horizon: int, cfg: dict) -> pd.DataFrame:
    """Features use ONLY years <= cutoff. Label uses years after cutoff (NaN if not yet observed)."""
    smooth = int(cfg.get("smooth_years", 3))
    cand_max = float(cfg.get("candidate_max_rca", 0.5))
    succ_min = float(cfg.get("success_min_rca", 1.0))
    yidx = {int(y): i for i, y in enumerate(years)}
    census = bool(cfg.get("census_mode", False))
    if cutoff not in yidx or (not census and cutoff - smooth + 1 not in yidx):
        return pd.DataFrame()
    i1 = yidx[cutoff]
    if census:
        # Census data (years with gaps, e.g. India's Economic Census 1990, 1998, 2005, 2013): strength is measured
        # at the census year itself; trend and growth compare with the previous census; the outcome is the next census.
        i0 = max(i1 - 1, 0)
        R = np.stack([rca(X[i0]), rca(X[i1])])
        R_mean = R[-1]
    else:
        i0 = yidx[cutoff - smooth + 1]
        R = np.stack([rca(X[i]) for i in range(i0, i1 + 1)])
        R_mean = R.mean(axis=0)
    M = R_mean >= succ_min
    phi = proximity(M)
    dens = density(M, phi)
    eci, pci = eci_pci(M)
    Xnow = X[i1]
    place_size = Xnow.sum(axis=1)
    act_size = Xnow.sum(axis=0)
    act_prev = X[i0].sum(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        span = (int(years[i1]) - int(years[i0])) if census else (smooth - 1)
        act_growth = np.where((act_prev > 0) & (act_size > 0), np.log(act_size / act_prev) / max(span, 1), 0.0)

    cand = (R_mean < cand_max) & (place_size[:, None] > 0) & (act_size[None, :] > 0)
    pi, ai = np.nonzero(cand)

    last = int(years[-1])
    h_eff = min(horizon, last - cutoff)
    label = np.full(len(pi), np.nan)
    if census:
        h_eff = int(years[i1 + 1]) - cutoff if i1 + 1 < len(years) else 0
        if h_eff >= 1:
            label = (rca(X[i1 + 1])[pi, ai] >= succ_min).astype(float)
    elif h_eff >= 1:
        lo = max(cutoff + 1, cutoff + h_eff - 1)
        idx = [yidx[y] for y in range(lo, cutoff + h_eff + 1) if y in yidx]
        R_fut = np.stack([rca(X[i]) for i in idx]).mean(axis=0)
        label = (R_fut[pi, ai] >= succ_min).astype(float)

    out = pd.DataFrame({
        "place_id": places[pi], "activity_id": acts[ai], "cutoff": cutoff, "horizon": h_eff,
        "density": dens[pi, ai], "rca_now": R[-1][pi, ai], "rca_trend": R[-1][pi, ai] - R[0][pi, ai],
        "pci": pci[ai], "eci": eci[pi], "log_place_size": np.log1p(place_size[pi]),
        "log_activity_size": np.log1p(act_size[ai]), "activity_growth": act_growth[ai],
        "diversity": M.sum(axis=1)[pi], "ubiquity": M.sum(axis=0)[ai],
        "value_now": Xnow[pi, ai], "label": label,
    })
    return out


def place_profile(years, places, acts, X, cutoff: int, cfg: dict) -> dict:
    """Current strengths of every place at the cutoff (for reports and the app)."""
    smooth = int(cfg.get("smooth_years", 3))
    yidx = {int(y): i for i, y in enumerate(years)}
    i1 = yidx[cutoff]
    i0 = yidx.get(cutoff - smooth + 1, i1)
    R_mean = np.stack([rca(X[i]) for i in range(i0, i1 + 1)]).mean(axis=0)
    M = R_mean >= float(cfg.get("success_min_rca", 1.0))
    eci, pci = eci_pci(M)
    return {"rca": R_mean, "M": M, "eci": eci, "pci": pci, "total": X[i1].sum(axis=1), "values": X[i1]}
