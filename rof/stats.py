# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Ranking metrics and paired statistics (preregistered)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from sklearn.metrics import average_precision_score, roc_auc_score


def place_metrics(y: np.ndarray, s: np.ndarray, k: int = 10) -> dict:
    y = np.asarray(y).astype(int)
    s = np.asarray(s, dtype=float)
    if np.isnan(s).all():
        return {"auc": np.nan, "ap": np.nan, f"p_at_{k}": np.nan, "n": len(y), "positives": int(y.sum())}
    s = np.nan_to_num(s, nan=-np.inf)
    out = {"n": len(y), "positives": int(y.sum())}
    if 0 < y.sum() < len(y):
        out["auc"] = roc_auc_score(y, s)
        out["ap"] = average_precision_score(y, s)
    else:
        out["auc"] = np.nan
        out["ap"] = np.nan
    top = np.argsort(-s, kind="mergesort")[:k]
    out[f"p_at_{k}"] = y[top].mean() if len(top) else np.nan
    return out


def paired_compare(a: np.ndarray, b: np.ndarray, n_boot: int, seed: int) -> dict:
    """Mean difference (b - a) over places, bootstrap 95% CI over places, Wilcoxon signed-rank p-value."""
    m = ~(np.isnan(a) | np.isnan(b))
    a, b = a[m], b[m]
    d = b - a
    if len(d) < 5:
        return {"n_places": int(len(d)), "mean_diff": np.nan, "ci_low": np.nan, "ci_high": np.nan, "p_value": np.nan}
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(d), (n_boot, len(d)))
    boots = d[idx].mean(axis=1)
    try:
        p = wilcoxon(d, zero_method="zsplit").pvalue if np.any(d != 0) else 1.0
    except ValueError:
        p = 1.0
    return {"n_places": int(len(d)), "mean_a": float(a.mean()), "mean_b": float(b.mean()),
            "mean_diff": float(d.mean()), "ci_low": float(np.percentile(boots, 2.5)),
            "ci_high": float(np.percentile(boots, 97.5)), "p_value": float(p)}


def holm(pvals: list[float]) -> list[float]:
    p = np.array([1.0 if (x is None or np.isnan(x)) else x for x in pvals])
    order = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, (m - rank) * p[i])
        adj[i] = min(1.0, running)
    return adj.tolist()


def add_holm(df: pd.DataFrame, col: str = "p_value") -> pd.DataFrame:
    df = df.copy()
    df["p_holm"] = holm(df[col].tolist())
    return df
