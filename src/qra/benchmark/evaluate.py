"""Temporal evaluation protocol of the benchmark (docs/benchmark/00_protocol.md §5-6).

* Clean time of a scenario: all of a ``none`` scenario; elsewhere [0, t_on) and [t_off + GRACE, t_end].
* An alarm is an up-crossing of the score above tau at a decision instant (the first instant of a segment counts
  as a crossing if the score is already above tau). False alarm = alarm in clean time; rate per clean hour.
* :func:`calibrate`: the smallest tau whose false-alarm rate on the calibration (validation) scenarios is at most
  ``fa_per_hour`` (primary budget: 1 per clean hour).
* :func:`episode_outcomes`: for each episode (attack or benign) the first alarm in [t_first_action, t_off + GRACE)
  is a detection; an alarm in [t_on, t_first_action) is a *pre-action* alarm (counted as a false alarm, not as a
  detection); an episode without detection is censored at t_off + GRACE. Delays are measured from t_on and from
  the first action, in seconds, issued requests and measured pairs.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import PS

GRACE_PS = 60 * PS
HOUR_PS = 3600 * PS


def clean_segments(times: np.ndarray, kind: str, t_on: int, t_off: int, grace: int = GRACE_PS) -> list[np.ndarray]:
    """Boolean masks (over ``times``) of the clean segments of a scenario."""
    if kind == "none":
        return [np.ones(len(times), bool)]
    return [times < t_on, times >= t_off + grace]


def _crossings(score: np.ndarray, mask: np.ndarray, taus: np.ndarray) -> np.ndarray:
    """Number of alarms (up-crossings of each tau, computed on the whole series) that fall in ``mask``. A score
    already above tau when a segment starts (e.g. a CUSUM still high after an episode) is the continuation of an
    earlier alarm, not a new one; only the very first decision instant of the run counts as a rise when above."""
    if not mask.any():
        return np.zeros(len(taus))
    above = score[None, :] > taus[:, None]
    rise = above.copy()
    rise[:, 1:] &= ~above[:, :-1]
    return rise[:, mask].sum(axis=1)


def calibrate(series: list[dict], fa_per_hour: float = 1.0, n_tau: int = 600) -> dict:
    """``series``: dicts with ``times``, ``score``, ``kind``, ``t_on``, ``t_off``. Returns tau, the achieved
    false-alarm count, clean hours and rate on these scenarios."""
    clean_scores, segs = [], []
    hours = 0.0
    step = None
    for s in series:
        t = s["times"]
        step = step or (int(t[1] - t[0]) if len(t) > 1 else PS)
        for m in clean_segments(t, s["kind"], s["t_on"], s["t_off"]):
            if m.any():
                segs.append((s["score"], m))
                clean_scores.append(s["score"][m])
                hours += m.sum() * step / HOUR_PS
    if not segs:
        return dict(tau=np.inf, fa=0, clean_hours=0.0, fa_rate=np.nan)
    allv = np.concatenate(clean_scores)
    qs = np.unique(np.concatenate([np.quantile(allv, np.linspace(0, 1, n_tau)), [allv.max()]]))
    taus = np.unique(np.concatenate([qs, np.nextafter(qs, np.inf)]))
    counts = np.zeros(len(taus))
    for score, m in segs:
        counts += _crossings(score, m, taus)
    ok = counts <= fa_per_hour * hours
    tau = float(taus[np.argmax(ok)]) if ok.any() else float(np.nextafter(allv.max(), np.inf))
    # the smallest tau meeting the budget; scores are compared with ">", so tau itself is admissible
    fa = int(counts[np.argmax(ok)]) if ok.any() else 0
    return dict(tau=tau, fa=fa, clean_hours=hours, fa_rate=fa / hours if hours else np.nan)


def alarm_times(times: np.ndarray, score: np.ndarray, tau: float) -> np.ndarray:
    above = score > tau
    rise = np.r_[above[:1], above[1:] & ~above[:-1]]
    return times[rise]


def false_alarms(times, score, tau, kind, t_on, t_off) -> tuple[int, float]:
    """(false alarms, clean hours) of one scenario: up-crossings in clean segments plus pre-action alarms are
    counted by :func:`episode_outcomes`; here only clean segments."""
    n, hours = 0, 0.0
    step = int(times[1] - times[0]) if len(times) > 1 else PS
    for m in clean_segments(times, kind, t_on, t_off):
        if m.any():
            n += int(_crossings(score, m, np.array([tau]))[0])
            hours += m.sum() * step / HOUR_PS
    return n, hours


def episode_outcome(times, score, tau, t_on, t_off, t_first_action, grace: int = GRACE_PS) -> dict:
    """Alarm rules of one episode (docs/benchmark/00_protocol.md §6): alarms are up-crossings. The first alarm in
    [t_first_action, t_off + grace) is the detection; later alarms in that interval are repeats of the same
    episode (neither detections nor false alarms). Alarms in [t_on, t_first_action), or anywhere in the episode
    when no action was executed, are false alarms (``n_pre_action``; their exposure ``pre_action_hours`` adds to
    the clean time of the false-alarm rate). Alarms after t_off + grace are late alarms, counted as false alarms
    by :func:`false_alarms`. No alarm: the delay is censored at t_off + grace."""
    al = alarm_times(times, score, tau)
    end = t_off + grace
    in_ep = al[(al >= t_on) & (al < end)]
    has_action = np.isfinite(t_first_action)
    pre = in_ep[in_ep < t_first_action] if has_action else in_ep
    det = in_ep[in_ep >= t_first_action] if has_action else np.array([], dtype=np.int64)
    t_det = int(det[0]) if len(det) else None
    pre_end = min(t_first_action, end) if has_action else end
    return dict(detected=t_det is not None, t_alarm=t_det, n_pre_action=int(len(pre)), alarm_in_episode=len(in_ep) > 0,
                pre_action_hours=max(pre_end - t_on, 0) / HOUR_PS, n_repeat_alarms=max(int(len(det)) - 1, 0),
                delay_on_s=(t_det - t_on) / PS if t_det is not None else np.nan,
                delay_action_s=(t_det - t_first_action) / PS if t_det is not None else np.nan,
                censor_s=(end - t_on) / PS)


def counts_until(obs, cost: pd.DataFrame, t_from: int, t_to: int) -> dict:
    """Resources between two instants: requests issued, pairs measured (consumed by measurement), and from the G0
    cost records of requests issued in the interval: elementary pairs generated / wasted and aggregated BK
    attempts (fast-generator attempts, not optical pulses)."""
    rq = obs.requests
    n_req = int(((rq.t_issue >= t_from) & (rq.t_issue <= t_to)).sum())
    par = obs.parities
    n_meas = int(((par.t_measured >= t_from) & (par.t_measured <= t_to)).sum()) if len(par) else 0
    c = cost[(cost.t_issue >= t_from) & (cost.t_issue <= t_to)]
    return dict(requests=n_req, measured_pairs=n_meas, eg_pairs=int(c.eg_success.sum()),
                wasted_pairs=int(c.pairs_wasted.sum()), bk_attempts=int(c.eg_success.sum() + c.eg_fail.sum()))


def bootstrap(df: pd.DataFrame, group: str, stat, n: int = 2000, seed: int = 12345) -> tuple[float, float, float]:
    """Point estimate and percentile 95 % interval of ``stat(df)`` resampling whole groups (seeds)."""
    est = stat(df)
    groups = df[group].unique()
    if len(groups) < 2:
        return est, np.nan, np.nan
    rng = np.random.default_rng(seed)
    by = {g: d for g, d in df.groupby(group)}
    vals = []
    for _ in range(n):
        pick = rng.choice(groups, size=len(groups), replace=True)
        vals.append(stat(pd.concat([by[g] for g in pick], ignore_index=True)))
    vals = np.asarray([v for v in vals if np.isfinite(v)])
    if not len(vals):
        return est, np.nan, np.nan
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return est, float(lo), float(hi)
