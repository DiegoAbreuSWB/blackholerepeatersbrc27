"""Learned window detectors (docs/benchmark/00_protocol.md §5): logistic regression, decision tree, k-NN and
Gaussian naive Bayes on the window features of :func:`qra.benchmark.detectors.window_features`, one feature set per
view, plus a metadata-only control.

Training label of a window (t - W, t]: at least one *executed* attack action in it (G0, training only). Benign
episodes and clean time are negatives. Preprocessing (imputation, scaling) and hyper-parameters are fitted on the
training split; the hyper-parameter is chosen by window PR-AUC (average precision) on the validation split. The
model's probability at each decision instant is the score that the temporal protocol of
:mod:`qra.benchmark.evaluate` calibrates (threshold on validation clean time) and evaluates on test.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from .detectors import FEATURES

MODELS = {
    "lr": [dict(C=c) for c in (0.01, 0.1, 1.0, 10.0)],
    "tree": [dict(max_depth=d, min_samples_leaf=m) for d in (3, 5, 8) for m in (5, 20)],
    "knn": [dict(n_neighbors=k) for k in (5, 15, 45)],
    "nb": [dict(var_smoothing=v) for v in (1e-9, 1e-6, 1e-3)],
}
META_FEATURES = ["rel_time", "is_grid", "is_ba", "is_r1r2", "is_ideal", "pswap_lt1", "target_share"]


def _model(name: str, params: dict):
    if name == "lr":
        est = LogisticRegression(C=params["C"], class_weight="balanced", max_iter=2000)
    elif name == "tree":
        est = DecisionTreeClassifier(class_weight="balanced", random_state=0, **params)
    elif name == "knn":
        est = KNeighborsClassifier(weights="distance", **params)
    elif name == "nb":
        est = GaussianNB(**params)
    else:
        raise ValueError(name)
    return make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), est)


def fit_select(name: str, Xtr, ytr, Xva, yva, seed: int = 0):
    """Fit every hyper-parameter setting on train, keep the best validation average precision. k-NN is fitted on a
    class-stratified subsample of at most 20 000 training windows (cost)."""
    rng = np.random.default_rng(seed)
    if name == "knn" and len(ytr) > 20000:
        pos = np.where(ytr == 1)[0]
        neg = np.where(ytr == 0)[0]
        keep = np.r_[pos, rng.choice(neg, size=min(len(neg), 20000 - len(pos)), replace=False)]
        Xtr, ytr = Xtr[keep], ytr[keep]
    best, best_ap, best_p = None, -1.0, None
    for params in MODELS[name]:
        m = _model(name, params)
        m.fit(Xtr, ytr)
        ap = average_precision_score(yva, m.predict_proba(Xva)[:, 1]) if yva.sum() else 0.0
        if ap > best_ap:
            best, best_ap, best_p = m, ap, params
    return best, best_p, best_ap


def meta_features(frame: pd.DataFrame) -> np.ndarray:
    """Metadata-only control: relative time and scenario factors that a detector could exploit as proxies."""
    return frame[META_FEATURES].to_numpy(float)


def view_matrix(frame: pd.DataFrame, view: str) -> np.ndarray:
    return frame[FEATURES[view]].to_numpy(float)
