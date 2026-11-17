"""Small statistics helpers for the IDS framework, on numpy/scipy only (scikit-learn is not a dependency).

* :func:`standardize` -- column z-scores with the mean/scale returned so a test set reuses the train ones;
* :func:`fit_logistic` / :func:`predict_proba` -- L2-penalised logistic regression fitted with L-BFGS
  (``scipy.optimize.minimize``); the intercept is not penalised;
* :func:`roc_auc` -- rank-based (Mann-Whitney) ROC AUC with average ranks for ties;
* :func:`group_folds` -- k folds by group (scenario), so no scenario is split between train and test;
* :func:`f1_threshold` / :func:`precision_recall` -- operating point chosen on one split, applied on another.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import rankdata


@dataclass(frozen=True)
class LogisticModel:
    """Fitted logistic regression: P(y=1 | x) = expit(intercept + x . coef)."""
    coef: np.ndarray
    intercept: float
    converged: bool


def _2d(X) -> np.ndarray:
    X = np.asarray(X, dtype=float)
    return X[:, None] if X.ndim == 1 else X


def _binary(y) -> np.ndarray:
    y = np.asarray(y)
    if y.dtype == bool:
        return y.astype(float)
    y = y.astype(float)
    if not np.isin(y, (0.0, 1.0)).all():
        raise ValueError("labels must be binary (0/1 or bool)")
    return y


def standardize(X, mean=None, scale=None) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """``(X - mean) / scale`` column-wise; mean/scale estimated from ``X`` when not given (constant columns
    get scale 1). Returns ``(Z, mean, scale)``."""
    X = _2d(X)
    mean = X.mean(axis=0) if mean is None else np.asarray(mean, dtype=float)
    if scale is None:
        scale = X.std(axis=0)
        scale = np.where(scale > 0, scale, 1.0)
    return (X - mean) / scale, mean, np.asarray(scale, dtype=float)


def fit_logistic(X, y, l2: float = 1e-3, sample_weight=None, max_iter: int = 1000) -> LogisticModel:
    """Minimise the weighted mean log-loss + ``l2/2 * ||coef||^2`` (intercept unpenalised)."""
    X, y = _2d(X), _binary(y)
    n, d = X.shape
    if n != len(y):
        raise ValueError(f"X has {n} rows, y has {len(y)}")
    if n == 0:
        raise ValueError("cannot fit on an empty sample")
    w = np.ones(n) if sample_weight is None else np.asarray(sample_weight, dtype=float)
    if (w < 0).any() or w.sum() <= 0:
        raise ValueError("sample weights must be non-negative with a positive sum")
    w = w / w.sum()

    def loss_grad(theta: np.ndarray) -> tuple[float, np.ndarray]:
        b, beta = theta[0], theta[1:]
        z = b + X @ beta
        loss = float(np.sum(w * (np.logaddexp(0.0, z) - y * z)) + 0.5 * l2 * beta @ beta)
        r = w * (expit(z) - y)
        return loss, np.concatenate(([r.sum()], X.T @ r + l2 * beta))

    p = float(np.clip(np.sum(w * y), 1e-6, 1 - 1e-6))
    theta0 = np.zeros(d + 1)
    theta0[0] = np.log(p / (1 - p))
    res = minimize(loss_grad, theta0, jac=True, method="L-BFGS-B", options={"maxiter": max_iter})
    return LogisticModel(coef=res.x[1:].copy(), intercept=float(res.x[0]), converged=bool(res.success))


def predict_proba(model: LogisticModel, X) -> np.ndarray:
    """P(y = 1 | X) under a fitted :class:`LogisticModel`."""
    return expit(model.intercept + _2d(X) @ model.coef)


def roc_auc(y, score) -> float:
    """ROC AUC = P(score_pos > score_neg) + P(tie)/2, from average ranks. NaN when a class is absent."""
    y = _binary(y).astype(bool)
    score = np.asarray(score, dtype=float)
    if len(y) != len(score):
        raise ValueError(f"y has {len(y)} entries, score has {len(score)}")
    if np.isnan(score).any():
        raise ValueError("scores contain NaN")
    n1 = int(y.sum())
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return float("nan")
    ranks = rankdata(score)  # average ranks: ties count 1/2
    return float((ranks[y].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def group_folds(groups, k: int = 5, seed: int = 0) -> list[tuple[np.ndarray, np.ndarray]]:
    """``k`` (train_idx, test_idx) folds with every group entirely on one side (groups shuffled by ``seed``)."""
    groups = np.asarray(groups)
    uniq = np.array(sorted(set(groups.tolist()), key=lambda g: (str(type(g)), g)), dtype=object)
    if len(uniq) < 2:
        raise ValueError("need at least two groups for grouped folds")
    k = min(int(k), len(uniq))
    perm = np.random.default_rng(seed).permutation(len(uniq))
    folds = []
    for chunk in np.array_split(uniq[perm], k):
        test = np.isin(groups, chunk)
        folds.append((np.flatnonzero(~test), np.flatnonzero(test)))
    return folds


def precision_recall(y, score, threshold: float) -> tuple[float, float, float]:
    """Precision, recall and F1 of the rule ``score >= threshold`` (precision NaN when nothing is flagged)."""
    y = _binary(y).astype(bool)
    pred = np.asarray(score, dtype=float) >= threshold
    tp = int(np.count_nonzero(pred & y))
    fp = int(np.count_nonzero(pred & ~y))
    fn = int(np.count_nonzero(~pred & y))
    precision = tp / (tp + fp) if tp + fp else float("nan")
    recall = tp / (tp + fn) if tp + fn else float("nan")
    f1 = 2 * tp / (2 * tp + fp + fn) if tp else 0.0
    return precision, recall, f1


def f1_threshold(y, score) -> float:
    """Threshold among the observed scores that maximises F1 of ``score >= threshold`` (highest on ties).

    Returns ``inf`` (flag nothing) when there is no positive label.
    """
    y = _binary(y).astype(bool)
    score = np.asarray(score, dtype=float)
    if not y.any():
        return float("inf")
    order = np.argsort(-score, kind="stable")
    s, yy = score[order], y[order]
    tp = np.cumsum(yy)
    fp = np.cumsum(~yy)
    last = np.r_[s[1:] != s[:-1], True]  # a threshold flags every score >= it: evaluate at the end of ties
    f1 = np.where(last, 2 * tp / (tp + fp + y.sum()), -1.0)
    return float(s[int(np.argmax(f1))])
