"""Causal window features over the G1 controller view (``docs/ids/02_dataset_schema_proposal.md`` §4).

For a window with decision instant ``t_decision_ps`` and width ``W = t_end_ps - t_start_ps`` a G1 row is
used only when ``t_available_ps <= t_decision_ps`` (the causal cut) and, by ``time_basis``:

* ``"event"`` (default, ``docs/ids/02_dataset_schema_proposal.md`` §4): ``t_decision_ps - W <= t_event_ps <
  t_decision_ps``, half-open like the label windows of :mod:`qra.framework.labels`, so with ``stride == W``
  a row lands in the same window as its label. A row whose delivery delay ``t_available_ps - t_event_ps``
  exceeds ``W`` minus its offset in the window is in no window at all (a warning is issued when a row's
  delay exceeds ``W``): use ``"available"`` when collection delays are comparable to ``W``;
* ``"available"``: ``t_decision_ps - W < t_available_ps <= t_decision_ps`` and ``t_event_ps <=
  t_decision_ps`` (what reached the controller during the last ``W``); with ``stride == W`` every row is
  counted exactly once whatever its delay.

Rows with no ``t_available_ps`` or no ``t_event_ps`` never count; a row available before its own event
(``t_available_ps < t_event_ps``) is malformed and raises ``ValueError``. Any ``g0_*`` column (ground truth,
any case) is dropped on entry and never read; asking for one explicitly, or passing a G1 table that carries
a label column (:data:`qra.framework.labels.LABEL_COLUMNS`), is an error. Only the first available
``OUTCOME_KNOWN`` row of a request counts (the labels keep one outcome per request too).

G1 columns read (as written by ``qra.framework.exporter``): ``kind``, ``t_event_ps``, ``t_available_ps``,
``request_id``, ``outcome`` and ``latency_ps`` (``OUTCOME_KNOWN``), ``reported_success`` and ``node_uid``
(``SWAP`` self-reports; ``source`` when ``node_uid`` is absent), ``src_uid`` (``REQUEST_ISSUED``).

The origin of an outcome (for the per-source dispersion) is the outcome row's own ``src_uid`` when it has
one, else the ``src_uid`` of its ``REQUEST_ISSUED`` row **if that row is available by** ``t_decision_ps``;
this lookup may reach before the window start (the request was issued earlier) but never past the causal
cut. Outcomes whose origin is not yet known are left out of the dispersion only.
"""
from __future__ import annotations

from collections.abc import Sequence

import warnings

import numpy as np
import pandas as pd

from .labels import LABEL_COLUMNS

G0_PREFIX = "g0_"
TIME_BASES = ("event", "available")
OUTCOMES = ("SUCCESS", "FAIL_SWAP", "TIMEOUT", "REJECTED", "NO_ROUTE")
_NEVER = np.iinfo(np.int64).max


def _col(df: pd.DataFrame, name: str) -> pd.Series:
    return df[name] if name in df.columns else pd.Series([None] * len(df), index=df.index, dtype=object)


def _times(series: pd.Series) -> np.ndarray:
    """Integer ps; missing -> ``_NEVER`` (a row without a time is never inside any window)."""
    s = pd.to_numeric(series, errors="coerce")
    out = np.full(len(s), _NEVER, dtype=np.int64)
    ok = s.notna().to_numpy()
    out[ok] = s[ok].to_numpy(dtype=np.int64)
    return out


def _codes(series: pd.Series) -> tuple[np.ndarray, int]:
    """Deterministic integer codes (sorted labels); missing -> -1."""
    codes, uniques = pd.factorize(series.astype(object).where(series.notna(), None), sort=True)
    return codes.astype(np.int64), len(uniques)


def _entropy_bits(counts: np.ndarray) -> float:
    total = counts.sum()
    if total == 0:
        return 0.0
    p = counts[counts > 0] / total
    return float(-(p * np.log2(p)).sum())


def _is_g0(name) -> bool:
    return str(name).lower().startswith(G0_PREFIX)


def _first_outcomes(is_out: np.ndarray, rid: np.ndarray, t_av: np.ndarray, t_ev: np.ndarray) -> np.ndarray:
    """``is_out`` restricted to the first available ``OUTCOME_KNOWN`` row of each request (ties: ``t_event_ps``,
    then row order). Rows without a request id are kept."""
    keep = is_out.copy()
    idx = np.flatnonzero(is_out & ~np.isnan(rid))
    seen: set[float] = set()
    for i in idx[np.lexsort((idx, t_ev[idx], t_av[idx]))]:
        if rid[i] in seen:
            keep[i] = False
        seen.add(rid[i])
    return keep


def window_features(g1: pd.DataFrame, windows: pd.DataFrame, extra_columns: Sequence[str] = (),
                    time_basis: str = "event") -> pd.DataFrame:
    """One row per window (``window_id``, ``t_decision_ps`` + features), deterministic, G1 only.

    Features: ``n_outcomes`` and ``n_outcome_<outcome>`` (``OUTCOME_KNOWN`` rows by outcome, ``other`` for
    values outside ``OUTCOMES``), ``success_rate``, ``failure_rate`` (``1 - success_rate``, the rate read by
    ``baselines.threshold_rate``), ``latency_mean_ps`` / ``latency_max_ps``,
    ``n_failure_reports`` (``SWAP`` self-reports with ``reported_success == False``),
    ``n_reporting_nodes``, ``failure_reports_max_per_node``, ``failure_reports_entropy_bits`` (Shannon
    entropy of failure reports across reporting nodes), ``n_sources`` / ``src_success_rate_std``
    (population std of per-origin success rates), ``n_requests_issued``, ``n_issued_no_outcome`` and
    ``missing_rate`` (issued in the window with no outcome available by the decision instant).
    ``extra_columns``: further numeric G1 columns aggregated as ``<c>_mean`` / ``<c>_max``; a ``g0_*``
    or label name raises ``ValueError``. Rates and means are NaN when their denominator is empty. ``time_basis``:
    ``"event"`` or ``"available"`` (module docstring).
    """
    if time_basis not in TIME_BASES:
        raise ValueError(f"time_basis must be one of {TIME_BASES}, got {time_basis!r}")
    leaked = [c for c in extra_columns if _is_g0(c) or c in LABEL_COLUMNS]
    leaked += [c for c in g1.columns if c in LABEL_COLUMNS and c not in leaked]
    if leaked:
        raise ValueError(f"ground-truth columns cannot be features: {leaked}")
    g1 = g1.loc[:, [c for c in g1.columns if not _is_g0(c)]]
    assert not any(_is_g0(c) for c in g1.columns)
    absent = [c for c in extra_columns if c not in g1.columns]
    if absent:
        raise KeyError(f"extra_columns not in G1: {absent}")

    kind = _col(g1, "kind").astype(object).to_numpy()
    t_ev = _times(_col(g1, "t_event_ps"))
    t_av = _times(_col(g1, "t_available_ps"))
    rid = pd.to_numeric(_col(g1, "request_id"), errors="coerce").to_numpy(dtype=float)
    timed = (t_ev != _NEVER) & (t_av != _NEVER)
    if np.any(timed & (t_av < t_ev)):
        raise ValueError(f"{int(np.count_nonzero(timed & (t_av < t_ev)))} G1 row(s) with t_available_ps < t_event_ps")
    widths = windows["t_end_ps"].to_numpy(dtype=np.int64) - windows["t_start_ps"].to_numpy(dtype=np.int64)
    if time_basis == "event" and len(widths) and np.any(t_av[timed] - t_ev[timed] > widths.min()):
        warnings.warn("G1 rows delayed by more than the window width fall in no event-time window; "
                      "consider time_basis='available'", stacklevel=2)

    is_out = _first_outcomes(kind == "OUTCOME_KNOWN", rid, t_av, t_ev)
    is_issue = kind == "REQUEST_ISSUED"
    outcome = _col(g1, "outcome").astype(object).to_numpy()
    out_idx = np.full(len(g1), len(OUTCOMES), dtype=np.int64)          # "other"
    for i, name in enumerate(OUTCOMES):
        out_idx[outcome == name] = i
    success = is_out & (outcome == "SUCCESS")
    latency = pd.to_numeric(_col(g1, "latency_ps"), errors="coerce").to_numpy(dtype=float)

    rep_col = "node_uid" if "node_uid" in g1.columns else "source"
    fail_report = (kind == "SWAP") & _col(g1, "reported_success").eq(False).fillna(False).to_numpy(dtype=bool)
    reporter, n_reporters = _codes(_col(g1, rep_col))
    fail_report &= reporter >= 0

    # origin of each outcome row: own src_uid, else that of its REQUEST_ISSUED row (with that row's t_available)
    src, n_src = _codes(_col(g1, "src_uid"))
    src_known_at = np.where(src >= 0, np.iinfo(np.int64).min, _NEVER)
    first_issue: dict[float, tuple[int, int]] = {}
    for i in np.flatnonzero(is_issue & (src >= 0) & ~np.isnan(rid)):
        if rid[i] not in first_issue or t_av[i] < first_issue[rid[i]][1]:
            first_issue[rid[i]] = (int(src[i]), int(t_av[i]))
    out_src = src.copy()
    for i in np.flatnonzero(is_out & (src < 0) & ~np.isnan(rid)):
        if rid[i] in first_issue:
            out_src[i], src_known_at[i] = first_issue[rid[i]]

    extras = {c: pd.to_numeric(g1[c], errors="coerce").to_numpy(dtype=float) for c in extra_columns}

    rows = []
    for w in windows.itertuples(index=False):
        t_dec = int(getattr(w, "t_decision_ps", w.t_end_ps))
        width = int(w.t_end_ps) - int(w.t_start_ps)
        if time_basis == "event":
            m = (t_av <= t_dec) & (t_ev >= t_dec - width) & (t_ev < t_dec)
        else:
            m = (t_av <= t_dec) & (t_av > t_dec - width) & (t_ev <= t_dec)
        mo = m & is_out
        n_out = int(np.count_nonzero(mo))
        by_out = np.bincount(out_idx[mo], minlength=len(OUTCOMES) + 1)
        lat = latency[mo]
        lat = lat[~np.isnan(lat)]
        fails = np.bincount(reporter[m & fail_report], minlength=max(n_reporters, 1))
        so = mo & (out_src >= 0) & (src_known_at <= t_dec)
        tot_s = np.bincount(out_src[so], minlength=max(n_src, 1))
        ok_s = np.bincount(out_src[so & success], minlength=max(n_src, 1))
        rates = ok_s[tot_s > 0] / tot_s[tot_s > 0]
        issued = np.unique(rid[m & is_issue & ~np.isnan(rid)])
        answered = np.unique(rid[mo & ~np.isnan(rid)])
        n_issued = int(np.count_nonzero(m & is_issue))
        n_missing = int(np.count_nonzero(~np.isin(issued, answered)))
        row = dict(window_id=int(w.window_id), t_decision_ps=t_dec, n_outcomes=n_out)
        for i, name in enumerate(OUTCOMES):
            row[f"n_outcome_{name.lower()}"] = int(by_out[i])
        row["n_outcome_other"] = int(by_out[len(OUTCOMES)])
        row.update(success_rate=by_out[0] / n_out if n_out else np.nan,
                   failure_rate=(n_out - by_out[0]) / n_out if n_out else np.nan,
                   latency_mean_ps=float(lat.mean()) if len(lat) else np.nan,
                   latency_max_ps=float(lat.max()) if len(lat) else np.nan,
                   n_failure_reports=int(fails.sum()), n_reporting_nodes=int(np.count_nonzero(fails)),
                   failure_reports_max_per_node=int(fails.max()),
                   failure_reports_entropy_bits=_entropy_bits(fails),
                   n_sources=int(len(rates)), src_success_rate_std=float(rates.std()) if len(rates) else np.nan,
                   n_requests_issued=n_issued, n_issued_no_outcome=n_missing,
                   missing_rate=n_missing / len(issued) if len(issued) else np.nan)
        for c, vals in extras.items():
            v = vals[m]
            v = v[~np.isnan(v)]
            row[f"{c}_mean"] = float(v.mean()) if len(v) else np.nan
            row[f"{c}_max"] = float(v.max()) if len(v) else np.nan
        rows.append(row)

    base = ["window_id", "t_decision_ps", "n_outcomes", *[f"n_outcome_{o.lower()}" for o in OUTCOMES],
            "n_outcome_other", "success_rate", "failure_rate", "latency_mean_ps", "latency_max_ps",
            "n_failure_reports", "n_reporting_nodes", "failure_reports_max_per_node",
            "failure_reports_entropy_bits", "n_sources", "src_success_rate_std", "n_requests_issued",
            "n_issued_no_outcome", "missing_rate"]
    cols = [*base, *[f"{c}_{a}" for c in extra_columns for a in ("mean", "max")]]
    df = pd.DataFrame(rows, columns=cols)
    for c in cols:
        if c in base and (c in ("window_id", "t_decision_ps") or c.startswith("n_")
                          or c == "failure_reports_max_per_node"):
            df[c] = df[c].astype(np.int64)
        else:
            df[c] = df[c].astype(float)
    return df
