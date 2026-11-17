"""Baseline detectors and their evaluation, with splits by scenario only (docs/ids/03 §2, docs/ids/05 §1).

Window-level models (``fit(X, y)`` then ``score(X)``; higher score = more likely attacked):

* :func:`majority` -- constant training prevalence (AUC 0.5 by construction; the floor every model must beat);
* :func:`threshold_rate` -- the failure-rate feature itself, with an F1-optimal threshold fitted on train;
* :func:`logistic_regression` -- L2 logistic regression on standardised features (:mod:`._stats`, no sklearn).

Sequential detector: :func:`cusum_per_node_src`, a one-sided Bernoulli CUSUM per (reporting node, request
source) stream of swap self-reports from the controller view (x = 1 when the node reports a failed swap). The
honest failure rate p0 is **estimated** from attack-free training scenarios (:func:`estimate_honest_rate`),
never taken from the simulator (audit finding L4); the alternative is ``p1 = ratio * p0``. Its window score
is the largest current statistic over all streams using only reports available by ``t_decision_ps``.

:func:`evaluate` fits on ``train``, picks every operating threshold on ``val`` (max F1) and reports AUC,
precision, recall and F1 on each remaining split (``test``, ``ood_*``), plus detection delay and false-alarm
rate for the CUSUM.
"""
from __future__ import annotations

from collections.abc import Mapping

import numpy as np
import pandas as pd

from ._stats import f1_threshold, fit_logistic, precision_recall, predict_proba, roc_auc, standardize
from .validator import check_split_groups, forbidden_columns

KEY_COLUMNS = ("scenario_id", "window_id")
NON_FEATURES = frozenset({"scenario_id", "window_id", "t_start_ps", "t_end_ps", "t_decision_ps", "stride_ps",
                          "split", "sampling_weight", "view"})
METRIC_COLUMNS = ["model", "split", "n_scenarios", "n_windows", "prevalence", "auc", "threshold", "precision",
                  "recall", "f1", "p0_hat", "p1", "detection_rate", "median_delay_ps", "false_alarm_rate"]


def refuse_leaks(columns) -> None:
    """Raise ``ValueError`` when a model input is ground truth or a label (:func:`validator.forbidden_columns`:
    ``g0_*`` in any case, truth-table and label columns and names derived from labels)."""
    leaked = forbidden_columns(columns)
    if leaked:
        raise ValueError(f"ground-truth or label columns in features: {leaked}")


def feature_columns(df: pd.DataFrame, exclude=()) -> list[str]:
    """Numeric/bool columns usable as features (keys, times, split and weights excluded). Refuses ground-truth
    and label columns (:func:`refuse_leaks`) other than those in ``exclude`` (the target)."""
    refuse_leaks(c for c in df.columns if c not in exclude)
    return [c for c in df.columns if c not in NON_FEATURES and c not in exclude
            and (pd.api.types.is_numeric_dtype(df[c]) or pd.api.types.is_bool_dtype(df[c]))]


def _matrix(df: pd.DataFrame, cols: list[str]) -> np.ndarray:
    """Missing values (e.g. a rate in a window without requests) are encoded as 0."""
    return df[cols].astype(float).fillna(0.0).to_numpy(dtype=float)


class Majority:
    name = "majority"

    def fit(self, X: pd.DataFrame, y) -> Majority:
        self.prevalence_ = float(np.mean(np.asarray(y, dtype=float))) if len(y) else 0.0
        return self

    def score(self, X: pd.DataFrame) -> np.ndarray:
        return np.full(len(X), self.prevalence_)


class ThresholdRate:
    name = "threshold_rate"

    def __init__(self, rate_col: str):
        refuse_leaks([rate_col])
        self.rate_col = rate_col

    def fit(self, X: pd.DataFrame, y) -> ThresholdRate:
        self.threshold_ = f1_threshold(y, self.score(X))
        return self

    def score(self, X: pd.DataFrame) -> np.ndarray:
        return _matrix(X, [self.rate_col])[:, 0]

    def predict(self, X: pd.DataFrame) -> np.ndarray:
        return self.score(X) >= self.threshold_


class LogisticBaseline:
    name = "logistic_regression"

    def __init__(self, feature_cols: list[str] | None = None, l2: float = 1e-3):
        self.feature_cols, self.l2 = feature_cols, l2

    def fit(self, X: pd.DataFrame, y) -> LogisticBaseline:
        self.cols_ = list(self.feature_cols) if self.feature_cols is not None else feature_columns(X)
        refuse_leaks(self.cols_)
        Z, self.mean_, self.scale_ = standardize(_matrix(X, self.cols_))
        self.model_ = fit_logistic(Z, np.asarray(y, dtype=bool), l2=self.l2)
        return self

    def score(self, X: pd.DataFrame) -> np.ndarray:
        return predict_proba(self.model_, standardize(_matrix(X, self.cols_), self.mean_, self.scale_)[0])


def majority() -> Majority:
    return Majority()


def find_rate_column(df: pd.DataFrame) -> str | None:
    """First feature column whose name looks like a failure rate (``*fail*rate*``, ``*fail*_prob``)."""
    cands = [c for c in feature_columns(df) if "fail" in str(c) and ("rate" in str(c) or str(c).endswith("_prob"))]
    return sorted(cands)[0] if cands else None


def threshold_rate(rate_col: str) -> ThresholdRate:
    return ThresholdRate(rate_col)


def logistic_regression(feature_cols: list[str] | None = None, l2: float = 1e-3) -> LogisticBaseline:
    return LogisticBaseline(feature_cols, l2)


# ---------------------------------------------------------------------------------------------
# CUSUM per (reporting node, source)
# ---------------------------------------------------------------------------------------------
def node_src_indicators(g1: pd.DataFrame) -> pd.DataFrame:
    """Failure indicators per (reporting node, request source) from the G1 controller view.

    One row per observed ``SWAP`` self-report whose request's ``REQUEST_ISSUED`` was observed too:
    ``scenario_id``, ``node`` (reporting ``node_uid``), ``src`` (request ``src_uid``), ``t_ps`` (when the
    controller has both the report and the request's source: the later of the two ``t_available_ps``) and
    ``x`` (1 = failure reported). Sorted by scenario and time.
    """
    g1 = g1 if "scenario_id" in g1.columns else g1.assign(scenario_id="")
    req = g1[g1["kind"].eq("REQUEST_ISSUED")][["scenario_id", "request_id", "src_uid", "t_available_ps"]]
    req = req.dropna(subset=["request_id", "src_uid", "t_available_ps"])
    req = req.sort_values("t_available_ps", kind="stable").drop_duplicates(["scenario_id", "request_id"])
    sw = g1[g1["kind"].eq("SWAP")][["scenario_id", "request_id", "node_uid", "reported_success", "t_available_ps"]]
    sw = sw.dropna(subset=["request_id", "node_uid", "reported_success", "t_available_ps"])
    m = sw.merge(req, on=["scenario_id", "request_id"], how="inner", suffixes=("", "_src"))
    t_ps = np.maximum(m["t_available_ps"].astype(np.int64).to_numpy(),
                      m["t_available_ps_src"].astype(np.int64).to_numpy())
    out = pd.DataFrame({"scenario_id": m["scenario_id"].astype(str).to_numpy(),
                        "node": m["node_uid"].to_numpy(), "src": m["src_uid"].to_numpy(),
                        "t_ps": t_ps,
                        "x": (~m["reported_success"].astype(bool)).astype(np.int8).to_numpy()})
    return out.sort_values(["scenario_id", "t_ps"], kind="stable").reset_index(drop=True)


def estimate_honest_rate(indicators: pd.DataFrame, scenarios) -> float:
    """Pooled failure fraction of the indicators of ``scenarios`` (attack-free training scenarios)."""
    sel = indicators[indicators["scenario_id"].isin(set(scenarios))]
    if not len(sel):
        raise ValueError("no indicator in the scenarios used to estimate the honest failure rate")
    return float(sel["x"].mean())


def cusum_per_node_src(indicators: pd.DataFrame, p0: float, p1: float | None = None, ratio: float = 2.0
                       ) -> pd.DataFrame:
    """One-sided Bernoulli CUSUM ``S <- max(0, S + llr(x))`` on every (scenario, node, src) stream.

    ``llr(1) = log(p1/p0)``, ``llr(0) = log((1-p1)/(1-p0))``, ``p1 = min(ratio * p0, 1 - 1e-6)`` by default;
    ``p0`` must be estimated from data (:func:`estimate_honest_rate`). Returns the indicators sorted by
    (scenario, time) with the statistic after each observation in column ``s``.
    """
    eps = 1e-6
    p0 = float(np.clip(p0, eps, 1 - eps))
    p1 = min(ratio * p0, 1 - eps) if p1 is None else float(p1)
    if not p0 < p1 < 1:
        raise ValueError(f"need p0 < p1 < 1, got p0={p0}, p1={p1}")
    up, down = np.log(p1 / p0), np.log((1 - p1) / (1 - p0))
    df = indicators.sort_values(["scenario_id", "t_ps"], kind="stable").reset_index(drop=True)
    codes = df.groupby(["scenario_id", "node", "src"], sort=True, dropna=False).ngroup().to_numpy()
    inc = np.where(df["x"].to_numpy() == 1, up, down)
    state = np.zeros(int(codes.max()) + 1 if len(codes) else 0)
    s = np.empty(len(df))
    for i, (c, d) in enumerate(zip(codes, inc)):
        state[c] = max(0.0, state[c] + d)
        s[i] = state[c]
    return df.assign(s=s, p0=p0, p1=p1)


def _running_max(stats: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    """Times and the maximum over streams of their current statistic after each observation (one scenario)."""
    keys = list(zip(stats["node"], stats["src"]))
    cur: dict = {}
    best, out = 0.0, np.empty(len(stats))
    for i, (k, v) in enumerate(zip(keys, stats["s"].to_numpy())):
        old = cur.get(k, 0.0)
        cur[k] = v
        if v >= best:
            best = v
        elif old >= best:  # the stream holding the maximum went down
            best = max(cur.values())
        out[i] = best
    return stats["t_ps"].to_numpy(dtype=np.int64), out


def cusum_window_scores(stats: pd.DataFrame, windows: pd.DataFrame) -> np.ndarray:
    """Per window (``scenario_id``, ``t_decision_ps``): max current CUSUM over streams, reports with
    ``t_ps <= t_decision_ps`` only (0 before the first report)."""
    scores = np.zeros(len(windows))
    sid = windows["scenario_id"].astype(str).to_numpy()
    t_dec = windows["t_decision_ps"].to_numpy(dtype=np.int64)
    for s, grp in stats.groupby("scenario_id", sort=False):
        mask = sid == str(s)
        if not mask.any():
            continue
        t, run = _running_max(grp)
        idx = np.searchsorted(t, t_dec[mask], side="right") - 1
        scores[mask] = np.where(idx >= 0, run[np.maximum(idx, 0)], 0.0)
    return scores


def alarm_times(stats: pd.DataFrame, h: float, after: Mapping[str, float] | None = None) -> dict[str, int | None]:
    """First report time with ``s >= h`` per scenario (at or after ``after[scenario]`` when given)."""
    out: dict[str, int | None] = {}
    for s, grp in stats.groupby("scenario_id", sort=True):
        hit = grp["s"].to_numpy() >= h
        if after is not None and after.get(s) is not None:
            hit &= grp["t_ps"].to_numpy() >= after[s]
        out[str(s)] = int(grp["t_ps"].to_numpy()[np.argmax(hit)]) if hit.any() else None
    return out


# ---------------------------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------------------------
def scenario_splits(split, data: pd.DataFrame) -> pd.Series:
    """Split of every row, from a column name (constant per scenario) or a scenario -> split mapping."""
    if isinstance(split, str):
        n = data.groupby("scenario_id")[split].nunique(dropna=False)
        if (n > 1).any():
            raise ValueError(f"split must be constant within a scenario: {sorted(n[n > 1].index)[:5]}")
        return data[split].astype(str)
    mapping = dict(split.items()) if isinstance(split, (Mapping, pd.Series)) else dict(split)
    out = data["scenario_id"].map(mapping)
    if out.isna().any():
        raise ValueError(f"scenarios without a split: {sorted(set(data.loc[out.isna(), 'scenario_id']))[:5]}")
    return out.astype(str)


def label_onsets(labels: pd.DataFrame, label_col: str) -> dict[str, int]:
    """Attack onset per scenario approximated by the start of its first positive window."""
    pos = labels[labels[label_col].astype(bool)]
    tcol = "t_start_ps" if "t_start_ps" in pos.columns else "t_decision_ps"
    return {str(k): int(v) for k, v in pos.groupby("scenario_id")[tcol].min().items()}


def _row(model: str, split: str, y: np.ndarray, sc: np.ndarray, groups: np.ndarray, thr: float, **extra) -> dict:
    precision, recall, f1 = precision_recall(y, sc, thr)
    return dict(model=model, split=split, n_scenarios=len(set(groups.tolist())), n_windows=len(y),
                prevalence=float(y.mean()) if len(y) else float("nan"), auc=roc_auc(y, sc), threshold=thr,
                precision=precision, recall=recall, f1=f1, **extra)


def _val_threshold(y_val: np.ndarray, s_val: np.ndarray, y_tr: np.ndarray, s_tr: np.ndarray) -> float:
    """Max-F1 threshold on validation; on train when validation has no positive window."""
    return f1_threshold(y_val, s_val) if y_val.any() else f1_threshold(y_tr, s_tr)


def evaluate(features: pd.DataFrame, labels: pd.DataFrame, split, *, label_col: str = "attack_active",
             keys: tuple[str, ...] = KEY_COLUMNS, feature_cols: list[str] | None = None, rate_col: str | None = None,
             indicators: pd.DataFrame | None = None, onsets: Mapping[str, int] | None = None,
             cusum_ratio: float = 2.0, l2: float = 1e-3, split_groups: Mapping[str, str] | None = None
             ) -> pd.DataFrame:
    """Fit on ``train``, choose thresholds on ``val``, report on every other split (one row per model/split).

    ``split`` is a column name (in ``features`` or ``labels``, constant per scenario) or a scenario -> split
    mapping. With ``split_groups`` (scenario -> :func:`qra.framework.spec.split_group`), a group whose
    scenarios sit in different splits raises ``ValueError`` (same-seed scenarios share traffic, attacker
    placement and schedule). Ground-truth or label columns as inputs raise ``ValueError`` (:func:`refuse_leaks`).
    ``threshold_rate`` runs when a failure-rate column is given or found (:func:`find_rate_column`); the CUSUM
    runs when ``indicators`` (:func:`node_src_indicators`) are given, with p0 estimated from the attack-free
    training scenarios (all training scenarios when none is attack-free) and onsets from
    ``onsets`` or, failing that, the first positive window of each scenario.
    """
    keys = list(keys)
    extra = [c for c in (label_col, "t_decision_ps", "t_start_ps") if c in labels.columns and c not in features]
    if isinstance(split, str) and split not in features.columns and split in labels.columns:
        extra.append(split)
    data = features.merge(labels[keys + [c for c in extra if c not in keys]], on=keys, how="inner",
                          validate="one_to_one").reset_index(drop=True)
    data["scenario_id"] = data["scenario_id"].astype(str)
    sp = scenario_splits(split, data).to_numpy()
    y = data[label_col].astype(bool).to_numpy()
    groups = data["scenario_id"].to_numpy()
    if split_groups is not None:
        whole = check_split_groups({s: split_groups.get(s) for s in set(groups.tolist())}, dict(zip(groups, sp)))
        if not whole.passed:
            raise ValueError(f"split groups must stay in one split: {whole.detail}")
    tr, va = sp == "train", sp == "val"
    eval_splits = sorted(set(sp.tolist()) - {"train", "val"})
    if not tr.any() or not eval_splits:
        raise ValueError(f"need a train split and at least one evaluation split, got {sorted(set(sp.tolist()))}")

    excl = {label_col} | ({split} if isinstance(split, str) else set())
    cols = list(feature_cols) if feature_cols is not None else feature_columns(data, exclude=excl)
    refuse_leaks(cols)
    models = [majority()]
    rate = rate_col or find_rate_column(data[cols])
    if rate is not None:
        models.append(threshold_rate(rate))
    if cols:
        models.append(logistic_regression(cols, l2))

    rows = []
    for m in models:
        m.fit(data[tr], y[tr])
        thr = _val_threshold(y[va], m.score(data[va]), y[tr], m.score(data[tr]))
        for name in eval_splits:
            e = sp == name
            rows.append(_row(m.name, name, y[e], m.score(data[e]), groups[e], thr))

    if indicators is not None:
        ind = indicators.assign(scenario_id=indicators["scenario_id"].astype(str))
        train_ids = set(groups[tr].tolist())
        attacked = set(groups[y].tolist())
        honest = (train_ids - attacked) or train_ids
        p0 = estimate_honest_rate(ind, honest)
        stats = cusum_per_node_src(ind, p0, ratio=cusum_ratio)
        if "t_decision_ps" not in data.columns:
            raise ValueError("CUSUM evaluation needs t_decision_ps in features or labels")
        sc = cusum_window_scores(stats, data)
        thr = _val_threshold(y[va], sc[va], y[tr], sc[tr])
        on = {str(k): v for k, v in (onsets or label_onsets(data, label_col)).items()}
        first_any = alarm_times(stats, thr)
        first_after = alarm_times(stats, thr, after=on)
        for name in eval_splits:
            e = sp == name
            sids = sorted(set(groups[e].tolist()))
            hit = [s for s in sids if s in on and first_after.get(s) is not None]
            delays = [first_after[s] - on[s] for s in hit]
            false = [s for s in sids if first_any.get(s) is not None and (s not in on or first_any[s] < on[s])]
            n_att = sum(s in on for s in sids)
            rows.append(_row("cusum_per_node_src", name, y[e], sc[e], groups[e], thr, p0_hat=p0,
                             p1=float(stats["p1"].iloc[0]) if len(stats) else float("nan"),
                             detection_rate=len(hit) / n_att if n_att else float("nan"),
                             median_delay_ps=float(np.median(delays)) if delays else float("nan"),
                             false_alarm_rate=len(false) / len(sids) if sids else float("nan")))
    return pd.DataFrame(rows, columns=METRIC_COLUMNS)
