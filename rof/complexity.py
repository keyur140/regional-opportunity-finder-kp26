# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Economic complexity maths: RCA, proximity, relatedness density, ECI and PCI.

References: Balassa (1965) for RCA; Hidalgo et al. (2007) for proximity and the product space;
Hidalgo & Hausmann (2009) for ECI/PCI. All numbers are computed here with exact, deterministic code.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def panel(df: pd.DataFrame):
    """Long table (one outcome, one level) -> 3D array years x places x activities, plus labels."""
    years = np.array(sorted(df["year"].unique()))
    places = np.array(sorted(df["place_id"].unique()))
    acts = np.array(sorted(df["activity_id"].unique()))
    yi = {y: i for i, y in enumerate(years)}
    pi = {p: i for i, p in enumerate(places)}
    ai = {a: i for i, a in enumerate(acts)}
    X = np.zeros((len(years), len(places), len(acts)))
    np.add.at(X, (df["year"].map(yi).to_numpy(), df["place_id"].map(pi).to_numpy(),
                  df["activity_id"].map(ai).to_numpy()), df["value"].to_numpy(dtype=float))
    return years, places, acts, X


def rca(X: np.ndarray) -> np.ndarray:
    """Revealed comparative advantage for a places x activities matrix."""
    tot = X.sum()
    if tot <= 0:
        return np.zeros_like(X)
    place = X.sum(axis=1, keepdims=True)
    act = X.sum(axis=0, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = (X / place) / (act / tot)
    return np.nan_to_num(r, nan=0.0, posinf=0.0)


def proximity(M: np.ndarray) -> np.ndarray:
    """phi_ab = (number of places strong in both a and b) / max(ubiquity_a, ubiquity_b)."""
    M = M.astype(float)
    co = M.T @ M
    u = np.diag(co)
    denom = np.maximum(u[:, None], u[None, :])
    with np.errstate(divide="ignore", invalid="ignore"):
        phi = np.where(denom > 0, co / denom, 0.0)
    np.fill_diagonal(phi, 0.0)
    return phi


def density(M: np.ndarray, phi: np.ndarray) -> np.ndarray:
    """Relatedness density of each place to each activity (0 to 1)."""
    num = M.astype(float) @ phi
    den = phi.sum(axis=0, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        d = np.where(den > 0, num / den, 0.0)
    return d


def eci_pci(M: np.ndarray):
    """Economic Complexity Index (places) and Product Complexity Index (activities), standardised.

    Eigenvector method. Places or activities with zero diversity/ubiquity get NaN.
    """
    M = M.astype(float)
    kc = M.sum(axis=1)
    kp = M.sum(axis=0)
    rows = kc > 0
    cols = kp > 0
    eci = np.full(M.shape[0], np.nan)
    pci = np.full(M.shape[1], np.nan)
    Ms = M[np.ix_(rows, cols)]
    if Ms.shape[0] < 3 or Ms.shape[1] < 3:
        return eci, pci
    kcs, kps = Ms.sum(axis=1), Ms.sum(axis=0)
    A, B = Ms / kcs[:, None], Ms / kps[None, :]
    # Solve the eigenproblem on the smaller side and map it to the other side (same eigenvalues):
    # if (B.T A) w = l w then (A B.T)(A w) = l (A w). Mathematically identical, much faster for ~6,000 talukas.
    if Ms.shape[0] <= Ms.shape[1]:
        vals, vecs = np.linalg.eig(A @ B.T)
        v = vecs[:, np.argsort(-vals.real)[1]].real
        w = B.T @ v
    else:
        vals, vecs = np.linalg.eig(B.T @ A)
        w = vecs[:, np.argsort(-vals.real)[1]].real
        v = A @ w
    e = (v - v.mean()) / (v.std() + 1e-12)
    if np.corrcoef(e, kcs)[0, 1] < 0:
        e = -e
    p = (w - w.mean()) / (w.std() + 1e-12)
    # sign: complex products are made by complex places
    if np.corrcoef(p, (Ms * e[:, None]).sum(0) / kps)[0, 1] < 0:
        p = -p
    eci[rows] = e
    pci[cols] = p
    return eci, pci
