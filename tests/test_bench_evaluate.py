"""Temporal alarm rules and threshold calibration of the benchmark (docs/benchmark/00_protocol.md §6)."""
from __future__ import annotations

import numpy as np

from qra.benchmark import evaluate as E
from qra.benchmark.data import PS

STEP = 5 * PS
T = np.arange(1, 121, dtype=np.int64) * STEP          # 10 minutes of decision instants


def _score(on_idx=()):
    s = np.zeros(len(T))
    for i in on_idx:
        s[i] = 10.0
    return s


def test_detection_is_the_first_alarm_after_the_first_action():
    t_on, t_off, t_act = T[20], T[60], T[30]
    s = _score([25, 26, 40, 41, 50])                   # pre-action alarm, detection, repeat
    ep = E.episode_outcome(T, s, 5.0, int(t_on), int(t_off), float(t_act))
    assert ep["detected"] and ep["t_alarm"] == T[40]
    assert ep["n_pre_action"] == 1 and ep["n_repeat_alarms"] == 1
    assert np.isclose(ep["delay_action_s"], 50.0) and np.isclose(ep["delay_on_s"], 100.0)
    assert np.isclose(ep["pre_action_hours"], (t_act - t_on) / E.HOUR_PS)


def test_alarm_before_the_onset_is_not_a_detection_and_no_alarm_is_censored():
    t_on, t_off, t_act = T[20], T[60], T[30]
    ep = E.episode_outcome(T, _score([5]), 5.0, int(t_on), int(t_off), float(t_act))
    assert not ep["detected"] and ep["t_alarm"] is None and np.isnan(ep["delay_action_s"])
    assert np.isclose(ep["censor_s"], (t_off + E.GRACE_PS - t_on) / PS)
    n_fa, _ = E.false_alarms(T, _score([5]), 5.0, "attack", int(t_on), int(t_off))
    assert n_fa == 1


def test_episode_without_action_counts_its_alarms_as_false():
    t_on, t_off = T[20], T[60]
    ep = E.episode_outcome(T, _score([40]), 5.0, int(t_on), int(t_off), float("nan"))
    assert not ep["detected"] and ep["n_pre_action"] == 1
    assert np.isclose(ep["pre_action_hours"], (t_off + E.GRACE_PS - t_on) / E.HOUR_PS)


def test_a_statistic_still_high_after_the_episode_is_not_a_new_false_alarm():
    t_on, t_off = T[20], T[60]
    s = np.zeros(len(T))
    s[50:90] = 10.0                                    # rises during the episode, stays above past t_off + grace
    n_fa, hours = E.false_alarms(T, s, 5.0, "attack", int(t_on), int(t_off))
    assert n_fa == 0
    s[101] = 10.0                                      # a genuine late re-crossing after the statistic fell
    s[90:101] = 0.0
    n_fa, _ = E.false_alarms(T, s, 5.0, "attack", int(t_on), int(t_off))
    assert n_fa == 1


def test_calibration_meets_the_false_alarm_budget_on_its_own_data():
    rng = np.random.default_rng(0)
    series = [dict(times=T, score=rng.normal(size=len(T)), kind="none", t_on=0, t_off=0) for _ in range(60)]
    c = E.calibrate(series, fa_per_hour=1.0)
    total = sum(E.false_alarms(s["times"], s["score"], c["tau"], "none", 0, 0)[0] for s in series)
    hours = sum(E.false_alarms(s["times"], s["score"], c["tau"], "none", 0, 0)[1] for s in series)
    assert total <= hours + 1e-9 and total == c["fa"]
    lower = np.nextafter(c["tau"], -np.inf)
    total_lower = sum(E.false_alarms(s["times"], s["score"], lower, "none", 0, 0)[0] for s in series)
    assert total_lower >= total
