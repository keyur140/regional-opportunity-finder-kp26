# Regional Opportunity Finder (Study 1) — KP26 Research Lab
# Author: KEYUR SHAILESHKUMAR PATEL, KP26 Research Lab (independent)
# ORCID: https://orcid.org/0009-0008-5261-043X
# Affiliations: (1) MSc Artificial Intelligence student, Department of Computer Science,
#               Brunel University London, UK; (2) KP26 Research Lab, London, UK
# Note: Conducted independently; not an official Brunel University London project.
# License: AGPL-3.0-only, or commercial licence (see COMMERCIAL.md). Docs and outputs: CC BY 4.0.
"""Method A: the classic relatedness-density formula. Method B: machine learning (gradient boosting)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

from ..features import FEATURES


def score_density(table: pd.DataFrame) -> np.ndarray:
    return table["density"].to_numpy()


class MLModel:
    """Trained only on cutoffs whose outcome was already known at prediction time (no leakage)."""

    def __init__(self, seed: int, params: dict | None = None):
        p = {"max_iter": 300, "learning_rate": 0.05, "max_leaf_nodes": 31, "l2_regularization": 1.0}
        p.update(params or {})
        self.model = HistGradientBoostingClassifier(random_state=seed, **p)
        self.fitted = False
        self.train_cutoffs: list[int] = []

    def fit(self, train: pd.DataFrame):
        train = train.dropna(subset=["label"])
        if train["label"].nunique() < 2 or len(train) < 200:
            self.fitted = False
            return self
        self.model.fit(train[FEATURES].to_numpy(), train["label"].to_numpy().astype(int))
        self.train_cutoffs = sorted(train["cutoff"].unique().tolist())
        self.fitted = True
        return self

    def score(self, table: pd.DataFrame) -> np.ndarray:
        if not self.fitted:
            return np.full(len(table), np.nan)
        return self.model.predict_proba(table[FEATURES].to_numpy())[:, 1]


def tune_params(train: pd.DataFrame, seed: int, base: dict | None, grid: list[dict]) -> tuple[dict, dict]:
    """Safe self-tuning: choose gradient boosting settings using ONLY the training rows (all from the past).

    The newest training cutoff is held out as a validation year; each candidate setting is trained on the older
    cutoffs and scored by AUC on that validation year. The best setting is then refit on all training rows by
    the caller. The years being tested are never seen, so there is no leakage.
    Returns (best params, audit)."""
    from sklearn.metrics import roc_auc_score

    base = dict(base or {})
    train = train.dropna(subset=["label"])
    audit = {"tuned": False, "reason": "", "scores": []}
    if not grid or train["cutoff"].nunique() < 2:
        audit["reason"] = "fewer than 2 past cutoffs: default settings used"
        return base, audit
    val_c = int(train["cutoff"].max())
    fit, val = train[train["cutoff"] < val_c], train[train["cutoff"] == val_c]
    if fit["label"].nunique() < 2 or val["label"].nunique() < 2 or len(fit) < 200:
        audit["reason"] = "not enough past data to tune: default settings used"
        return base, audit
    best, best_auc = base, -1.0
    for i, g in enumerate(grid):
        params = {**base, **g}
        m = MLModel(seed, params).fit(fit)
        if not m.fitted:
            continue
        auc = float(roc_auc_score(val["label"].astype(int), m.score(val)))
        audit["scores"].append({"setting": i, "params": g, "validation_auc": round(auc, 5)})
        if auc > best_auc + 1e-12:
            best, best_auc = params, auc
    audit.update({"tuned": True, "validation_cutoff": val_c, "best_params": best, "best_validation_auc": round(best_auc, 5)})
    return best, audit


def training_rows(all_tables: pd.DataFrame, cutoff: int, horizon: int) -> pd.DataFrame:
    """Rows usable for training at a given cutoff: their label window must end on or before the cutoff."""
    t = all_tables
    return t[(t["cutoff"] + t["horizon"] <= cutoff) & (t["horizon"] == horizon) & t["label"].notna()]


class SklearnModel(MLModel):
    """Extra benchmark baselines on the same features: logistic regression and random forest."""

    def __init__(self, kind: str, seed: int):
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.linear_model import LogisticRegression
        from sklearn.pipeline import make_pipeline
        from sklearn.preprocessing import StandardScaler

        if kind == "logit":
            self.model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, C=1.0))
        elif kind == "rf":
            self.model = RandomForestClassifier(n_estimators=300, min_samples_leaf=20, n_jobs=-1, random_state=seed)
        else:
            raise ValueError(kind)
        self.fitted = False
        self.train_cutoffs = []

    def fit(self, train):
        train = train.dropna(subset=["label"])
        if train["label"].nunique() < 2 or len(train) < 200:
            return self
        X = np.nan_to_num(train[FEATURES].to_numpy(), nan=0.0)
        self.model.fit(X, train["label"].to_numpy().astype(int))
        self.train_cutoffs = sorted(train["cutoff"].unique().tolist())
        self.fitted = True
        return self

    def score(self, table):
        if not self.fitted:
            return np.full(len(table), np.nan)
        return self.model.predict_proba(np.nan_to_num(table[FEATURES].to_numpy(), nan=0.0))[:, 1]


def score_random(table, seed: int) -> np.ndarray:
    """Sanity floor: a method must beat random ordering."""
    return np.random.default_rng(seed).random(len(table))
