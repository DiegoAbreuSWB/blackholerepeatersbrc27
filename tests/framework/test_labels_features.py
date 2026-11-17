"""Labels (G0 only) and causal window features (G1 only) on hand-built events, truth tables and views."""
import math

import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.framework.features import window_features
from qra.framework.labels import make_windows, request_labels, window_labels

EVENT_KEYS = ["t_ps", "kind", "request_id", "node", "peer", "src", "dst", "route", "approved", "n_attempts",
              "label_fidelity", "reported_success", "meas_bits", "outcome", "latency_ps",
              "g0_natural_success", "g0_decided", "g0_executed", "g0_stage", "g0_f_phi_plus",
              "g0_concurrence", "g0_correlators", "g0_outcome_true"]


def ev(t, kind, rid, **kw):
    row = dict.fromkeys(EVENT_KEYS)
    row.update(t_ps=t, kind=kind, request_id=rid, **kw)
    return row


def request(rid, t, src, dst, route, swaps, outcome, true_outcome=None):
    """REQUEST_ISSUED, one SWAP per (node, decided, executed, reported_success) and OUTCOME_KNOWN."""
    rows = [ev(t, "REQUEST_ISSUED", rid, node=f"n{src}", peer=f"n{dst}", src=f"n{src}", dst=f"n{dst}",
               route=route)]
    for k, (node, decided, executed, reported) in enumerate(swaps):
        rows.append(ev(t + 100 + k, "SWAP", rid, node=f"n{node}", reported_success=reported,
                       g0_natural_success=not decided, g0_decided=decided, g0_executed=executed))
    rows.append(ev(t + 200, "OUTCOME_KNOWN", rid, node=f"n{src}", outcome=outcome, latency_ps=200,
                   g0_outcome_true=true_outcome or outcome))
    return rows


@pytest.fixture
def events():
    """Line 0-1-2-3; attacker n1 targets initiator n0 during [1000, 5000)."""
    rows = []
    rows += request(0, 100, 0, 3, "0-1-2-3", [(1, False, False, True), (2, False, False, True)], "SUCCESS")
    rows += request(1, 1100, 0, 3, "0-1-2-3", [(1, True, True, False)], "FAIL_SWAP")
    # decided but the natural coin failed: not executed (audit M5)
    rows += request(2, 2100, 0, 3, "0-1-2-3", [(1, True, False, False)], "FAIL_SWAP")
    rows += request(3, 3100, 3, 0, "3-2-1-0", [(2, False, False, True), (1, False, False, True)], "SUCCESS")
    # operation + report success: executed, reported success, request still a success
    rows += request(4, 4100, 0, 3, "0-1-2-3", [(1, True, True, True)], "SUCCESS")
    rows += request(5, 4500, 0, 1, "0-1", [], "SUCCESS")        # attacker is an endpoint, not interior
    return pd.DataFrame(rows, columns=EVENT_KEYS)


@pytest.fixture
def truth():
    return pd.DataFrame([
        dict(node=1, node_uid="u05", is_attacker=True, targets=["n0"], target_role="initiator",
             t_on_ps=1000, t_off_ps=5000),
        dict(node=2, node_uid="u07", is_attacker=False, targets=None, target_role=None,
             t_on_ps=None, t_off_ps=None),
    ])


# ---------------------------------------------------------------------------------------------
# windows
# ---------------------------------------------------------------------------------------------
def test_windows_tile_horizon():
    w = make_windows(6000, 1000, 1000)
    assert list(w.columns[:4]) == ["window_id", "t_start_ps", "t_end_ps", "t_decision_ps"]
    assert w["window_id"].tolist() == list(range(6))
    assert (w["t_decision_ps"] == w["t_end_ps"]).all()
    assert w["t_start_ps"].iloc[0] == 0 and w["t_end_ps"].iloc[-1] == 6000
    assert (w["t_start_ps"].iloc[1:].to_numpy() == w["t_end_ps"].iloc[:-1].to_numpy()).all()
    # every instant of the horizon belongs to exactly one half-open window
    t = np.arange(0, 6000, 37)
    hits = ((t[:, None] >= w["t_start_ps"].to_numpy()) & (t[:, None] < w["t_end_ps"].to_numpy())).sum(axis=1)
    assert (hits == 1).all()


def test_windows_cover_non_divisible_horizon_and_overlap():
    w = make_windows(6500, 1000, 1000)
    assert len(w) == 7 and w["t_end_ps"].iloc[-1] >= 6500
    assert ((w["t_end_ps"] - w["t_start_ps"]) == 1000).all()
    o = make_windows(6000, 1000, 500)
    assert o["t_start_ps"].tolist() == list(range(0, 5001, 500))
    assert o["t_end_ps"].iloc[-1] == 6000
    assert len(make_windows(500, 1000, 1000)) == 1
    with pytest.raises(ValueError):
        make_windows(6000, 0, 1000)


# ---------------------------------------------------------------------------------------------
# request labels
# ---------------------------------------------------------------------------------------------
def test_request_labels_decided_vs_executed_vs_failure(events, truth):
    r = request_labels(events, truth).set_index("request_id")
    assert r.index.tolist() == [0, 1, 2, 3, 4, 5]
    assert r["exposure"].tolist() == [True, True, True, False, True, False]
    assert r["exposure_in_epoch"].tolist() == [False, True, True, False, True, False]
    assert r.loc[1, "exposed_attacker_uids"] == ["u05"] and r.loc[3, "exposed_attacker_uids"] == []
    assert r["action_decided"].tolist() == [False, True, True, False, True, False]
    assert r["action_executed"].tolist() == [False, True, False, False, True, False]
    assert r["failure_with_action"].tolist() == [False, True, False, False, False, False]
    assert r.loc[1, "t_outcome_known_ps"] == 1300 and r.loc[1, "t_issue_ps"] == 1100


def test_request_labels_use_true_outcome_not_reported(events, truth):
    ev2 = events.copy()
    i = ev2.index[(ev2["kind"] == "OUTCOME_KNOWN") & (ev2["request_id"] == 4)][0]
    ev2.loc[i, "g0_outcome_true"] = "TIMEOUT"          # reported SUCCESS, physically not delivered in time
    r = request_labels(ev2, truth).set_index("request_id")
    assert r.loc[4, "outcome"] == "TIMEOUT" and r.loc[4, "failure_with_action"]


@pytest.mark.parametrize("role,expected", [
    ("initiator", [True, True, True, False, True, False]),
    ("dst", [False, False, False, True, False, False]),
    ("either", [True, True, True, True, True, False]),
    ("none", [True, True, True, True, True, False]),
])
def test_request_labels_target_roles(events, role, expected):
    truth = pd.DataFrame([dict(node="n1", targets="n0", target_role=role)])   # no is_attacker: all rows attack
    assert request_labels(events, truth)["exposure"].tolist() == expected


def test_request_labels_without_attackers(events):
    r = request_labels(events, pd.DataFrame([dict(node=1, is_attacker=False, targets=["n0"])]))
    assert not r["exposure"].any() and r["exposed_attacker_uids"].map(len).eq(0).all()
    assert r["action_executed"].tolist() == [False, True, False, False, True, False]   # from G0 SWAP only


# ---------------------------------------------------------------------------------------------
# window labels
# ---------------------------------------------------------------------------------------------
def test_window_labels(events, truth):
    w = window_labels(events, truth, make_windows(6000, 1000, 1000))
    assert w["attack_active"].tolist() == [False, True, True, True, True, False]   # [t_on, t_off) half-open
    assert w["n_decided"].tolist() == [0, 1, 1, 0, 1, 0]
    assert w["n_executed"].tolist() == [0, 1, 0, 0, 1, 0]
    assert w["n_exposed_requests"].tolist() == [1, 1, 1, 0, 1, 0]
    assert w["attacker_uids_executed"].tolist() == [[], ["u05"], [], [], ["u05"], []]
    assert w["active_and_executed"].tolist() == [False, True, False, False, True, False]


def test_window_labels_explicit_schedule_and_no_attacker(events, truth):
    windows = make_windows(6000, 1000, 1000)
    w = window_labels(events, truth, windows, schedule=(2500, 3000))
    assert w["attack_active"].tolist() == [False, False, True, False, False, False]
    w = window_labels(events, truth, windows, schedule=[(0, 1), (5999, None)])
    assert w["attack_active"].tolist() == [True, False, False, False, False, True]
    none = pd.DataFrame([dict(node=1, is_attacker=False)])
    assert not window_labels(events, none, windows, schedule=(0, 6000))["attack_active"].any()


def test_labels_deterministic(events, truth):
    windows = make_windows(6000, 1000, 500)
    pd.testing.assert_frame_equal(window_labels(events, truth, windows), window_labels(events, truth, windows))
    shuffled = events.sample(frac=1.0, random_state=3).reset_index(drop=True)
    pd.testing.assert_frame_equal(request_labels(events, truth), request_labels(shuffled, truth))
    pd.testing.assert_frame_equal(window_labels(events, truth, windows), window_labels(shuffled, truth, windows))


# ---------------------------------------------------------------------------------------------
# features
# ---------------------------------------------------------------------------------------------
G1_COLS = ["view", "kind", "request_id", "observer", "source", "trust", "t_event_ps", "t_available_ps",
           "node_uid", "peer_uid", "src_uid", "dst_uid", "route_uids", "approved", "reported_success",
           "outcome", "latency_ps", "consumed_by_measurement"]


def g1row(kind, rid, t_event, t_avail, **kw):
    row = dict.fromkeys(G1_COLS)
    row.update(view="G1", kind=kind, request_id=rid, observer="controller", t_event_ps=t_event,
               t_available_ps=t_avail, **kw)
    return row


@pytest.fixture
def g1():
    rows = [
        # window [0, 1000]
        g1row("REQUEST_ISSUED", 10, 100, 110, src_uid="uA"),
        g1row("REQUEST_ISSUED", 11, 150, 160, src_uid="uA"),
        g1row("REQUEST_ISSUED", 12, 200, 210, src_uid="uB"),
        g1row("SWAP", 10, 300, 320, node_uid="u1", reported_success=False),
        g1row("SWAP", 11, 310, 330, node_uid="u1", reported_success=False),
        g1row("SWAP", 12, 320, 340, node_uid="u2", reported_success=False),
        g1row("SWAP", 12, 330, 350, node_uid="u3", reported_success=True),
        g1row("OUTCOME_KNOWN", 10, 400, 450, outcome="FAIL_SWAP", latency_ps=300),
        g1row("OUTCOME_KNOWN", 12, 500, 1000, outcome="SUCCESS", latency_ps=300),   # available AT the cut
        g1row("OUTCOME_KNOWN", 11, 600, 1001, outcome="SUCCESS", latency_ps=450),   # one ps too late
        g1row("OUTCOME_KNOWN", 13, 700, 800, outcome="SUCCESS", latency_ps=100, src_uid="uB"),
        # window [1000, 2000]: request 20 issued before the window, request 21's issue row arrives late
        g1row("REQUEST_ISSUED", 20, 900, 950, src_uid="uC"),
        g1row("REQUEST_ISSUED", 21, 920, 2500, src_uid="uD"),
        g1row("OUTCOME_KNOWN", 99, 999, 1500, outcome="TIMEOUT", latency_ps=10),     # t_event before W start
        g1row("OUTCOME_KNOWN", 20, 1500, 1600, outcome="SUCCESS", latency_ps=600),
        g1row("OUTCOME_KNOWN", 21, 1550, 1700, outcome="REJECTED", latency_ps=630),
    ]
    return pd.DataFrame(rows, columns=G1_COLS)


def test_feature_values_and_causal_cut(g1):
    f = window_features(g1, make_windows(2000, 1000, 1000)).set_index("window_id")
    a = f.loc[0]
    # outcomes 10 (FAIL), 12 (SUCCESS, available exactly at t_decision), 13; 11 arrives 1 ps after the cut
    assert a["n_outcomes"] == 3 and a["n_outcome_success"] == 2 and a["n_outcome_fail_swap"] == 1
    assert math.isclose(a["success_rate"], 2 / 3)
    assert math.isclose(a["latency_mean_ps"], (300 + 300 + 100) / 3) and a["latency_max_ps"] == 300
    assert a["n_failure_reports"] == 3 and a["n_reporting_nodes"] == 2 and a["failure_reports_max_per_node"] == 2
    assert math.isclose(a["failure_reports_entropy_bits"], -(2 / 3 * math.log2(2 / 3) + 1 / 3 * math.log2(1 / 3)))
    # uA: 0/1 (request 11 not yet known), uB: 2/2 -> rates {0, 1}
    assert a["n_sources"] == 2 and math.isclose(a["src_success_rate_std"], 0.5)
    # issued in the window: 10, 11, 12, 20 (21's row arrives at 2500); no outcome yet: 11 (late) and 20
    assert a["n_requests_issued"] == 4 and a["n_issued_no_outcome"] == 2 and math.isclose(a["missing_rate"], 0.5)

    b = f.loc[1]
    # 11 (t_event 600) and 99 (t_event 999) are older than t_decision - W = 1000; 20 and 21 count
    assert b["n_outcomes"] == 2 and b["n_outcome_success"] == 1 and b["n_outcome_rejected"] == 1
    assert b["n_outcome_timeout"] == 0
    # origin of 20 looked up causally (issued before the window); 21's issue row is not available yet
    assert b["n_sources"] == 1 and b["src_success_rate_std"] == 0.0
    assert b["n_requests_issued"] == 0 and math.isnan(b["missing_rate"])
    assert b["n_failure_reports"] == 0 and b["failure_reports_entropy_bits"] == 0.0


def test_causal_cut_single_row():
    w = pd.DataFrame(dict(window_id=[0], t_start_ps=[0], t_end_ps=[1000], t_decision_ps=[1000]))
    def count(t_avail, t_event=500):
        g = pd.DataFrame([g1row("OUTCOME_KNOWN", 1, t_event, t_avail, outcome="SUCCESS", latency_ps=1)],
                         columns=G1_COLS)
        return int(window_features(g, w)["n_outcomes"].iloc[0])
    assert count(999) == 1 and count(1000) == 1 and count(1001) == 0
    assert count(900, t_event=0) == 1 and count(900, t_event=-1) == 0
    assert count(None) == 0


def test_features_ignore_g0_columns(g1):
    windows = make_windows(2000, 1000, 500)
    base = window_features(g1, windows)
    rng = np.random.default_rng(0)
    poisoned = g1.assign(g0_executed=rng.random(len(g1)) < 0.5, g0_outcome_true="SUCCESS",
                         g0_f_phi_plus=rng.random(len(g1)))
    pd.testing.assert_frame_equal(base, window_features(poisoned, windows))
    with pytest.raises(ValueError, match="g0_"):
        window_features(poisoned, windows, extra_columns=["g0_f_phi_plus"])
    with pytest.raises(ValueError):
        window_features(g1, windows, extra_columns=["latency_ps", "g0_executed"])   # even if absent


def test_features_extra_columns_and_determinism(g1):
    windows = make_windows(2000, 1000, 500)
    f = window_features(g1, windows, extra_columns=["latency_ps"])
    assert math.isclose(f.loc[f["window_id"] == 0, "latency_ps_mean"].iloc[0], 700 / 3)
    pd.testing.assert_frame_equal(f, window_features(g1, windows, extra_columns=["latency_ps"]))
    shuffled = g1.sample(frac=1.0, random_state=7).reset_index(drop=True)
    pd.testing.assert_frame_equal(f, window_features(shuffled, windows, extra_columns=["latency_ps"]))
    with pytest.raises(KeyError):
        window_features(g1, windows, extra_columns=["not_a_column"])


def test_end_to_end_with_exporter(events, truth):
    exporter = pytest.importorskip("qra.framework.exporter")
    # zero-length links: no propagation delay, every observation available at its event time
    views = exporter.export_views(events, {"graph": nx.path_graph(4), "link_length_km": 0.0},
                                  {"controller": 0}, np.random.default_rng(1))
    g1 = views["g1_controller"]
    assert not any(c.startswith("g0_") for c in g1.columns)
    windows = make_windows(6000, 1000, 1000)
    f = window_features(g1, windows)
    lab = window_labels(events, truth, windows)
    assert len(f) == len(lab) and (f["window_id"] == lab["window_id"]).all()
    assert f["n_outcomes"].sum() == 6 and f["n_requests_issued"].sum() == 6
    assert f["n_outcome_fail_swap"].sum() == 2 and f["n_issued_no_outcome"].sum() == 0
    assert f["n_failure_reports"].sum() == 2          # self-reported failures of requests 1 and 2


# ---------------------------------------------------------------------------------------------
# review fixes: failure-rate column, boundary alignment, late rows, malformed rows, leak guard
# ---------------------------------------------------------------------------------------------
W3 = pd.DataFrame(dict(window_id=[0, 1, 2], t_start_ps=[0, 100, 200], t_end_ps=[100, 200, 300],
                       t_decision_ps=[100, 200, 300]))


def frame(*rows):
    return pd.DataFrame(list(rows), columns=G1_COLS)


def test_failure_rate_is_found_by_threshold_baseline(g1):
    from qra.framework.baselines import find_rate_column
    f = window_features(g1, make_windows(2000, 1000, 1000))
    assert find_rate_column(f) == "failure_rate"
    assert np.allclose(f["failure_rate"], 1 - f["success_rate"], equal_nan=True)


def test_boundary_row_lands_in_the_window_of_its_label():
    windows = make_windows(2000, 1000, 1000)
    g = frame(g1row("SWAP", 1, 1000, 1000, node_uid="u1", reported_success=False),
              g1row("OUTCOME_KNOWN", 1, 1000, 1000, outcome="FAIL_SWAP", latency_ps=1))
    f = window_features(g, windows)
    assert f["n_failure_reports"].tolist() == [0, 1] and f["n_outcomes"].tolist() == [0, 1]
    events = pd.DataFrame([ev(1000, "SWAP", 1, node="n1", g0_decided=True, g0_executed=True)], columns=EVENT_KEYS)
    assert window_labels(events, None, windows)["n_executed"].tolist() == [0, 1]


def test_rows_delayed_beyond_the_window_need_the_available_basis():
    g = frame(g1row("OUTCOME_KNOWN", 1, 50, 180, outcome="SUCCESS", latency_ps=1))
    with pytest.warns(UserWarning, match="time_basis"):
        assert window_features(g, W3)["n_outcomes"].tolist() == [0, 0, 0]
    assert window_features(g, W3, time_basis="available")["n_outcomes"].tolist() == [0, 1, 0]
    # available basis: the causal cut still holds and an event at the boundary is usable at once
    g = frame(g1row("OUTCOME_KNOWN", 1, 100, 100, outcome="SUCCESS", latency_ps=1),
              g1row("OUTCOME_KNOWN", 2, 150, 301, outcome="SUCCESS", latency_ps=1))
    assert window_features(g, W3, time_basis="available")["n_outcomes"].tolist() == [1, 0, 0]
    with pytest.raises(ValueError, match="time_basis"):
        window_features(g, W3, time_basis="arrival")


def test_end_to_end_collection_delay_longer_than_window(events):
    exporter = pytest.importorskip("qra.framework.exporter")
    views = exporter.export_views(events, {"graph": nx.path_graph(4), "link_length_km": 0.0},
                                  {"controller": 0, "collection_delay_ps": 5000}, np.random.default_rng(1))
    windows = make_windows(12000, 1000, 1000)
    with pytest.warns(UserWarning):
        assert window_features(views["g1_controller"], windows)["n_outcomes"].sum() == 0
    f = window_features(views["g1_controller"], windows, time_basis="available")
    assert f["n_outcomes"].sum() == 6 and f["n_requests_issued"].sum() == 6


def test_malformed_times_are_never_counted_or_rejected():
    future = frame(g1row("OUTCOME_KNOWN", 1, 250, 50, outcome="SUCCESS", latency_ps=1))
    with pytest.raises(ValueError, match="t_available_ps < t_event_ps"):
        window_features(future, W3)
    untimed = frame(g1row("OUTCOME_KNOWN", 1, None, 50, outcome="SUCCESS", latency_ps=1))
    for basis in ("event", "available"):
        assert window_features(untimed, W3, time_basis=basis)["n_outcomes"].tolist() == [0, 0, 0]


def test_label_and_uppercase_ground_truth_columns_are_rejected():
    g = frame(g1row("OUTCOME_KNOWN", 1, 50, 60, outcome="SUCCESS", latency_ps=1))
    for col in ("attack_active", "failure_with_action", "G0_executed"):
        with pytest.raises(ValueError, match="ground-truth"):
            window_features(g.assign(**{col: 1.0}), W3, extra_columns=[col])
    with pytest.raises(ValueError, match="ground-truth"):
        window_features(g.assign(attack_active=True), W3)       # a label table merged into G1
    pd.testing.assert_frame_equal(window_features(g, W3), window_features(g.assign(G0_executed=True), W3))
    f = window_features(g.assign(n_hops=3.0), W3, extra_columns=["n_hops"])   # ``n_*`` extras stay float
    assert f["n_hops_mean"].tolist()[0] == 3.0 and math.isnan(f["n_hops_mean"].iloc[1])


def test_duplicate_outcomes_count_once():
    g = frame(g1row("OUTCOME_KNOWN", 1, 55, 55, outcome="FAIL_SWAP", latency_ps=1),
              g1row("OUTCOME_KNOWN", 1, 50, 50, outcome="SUCCESS", latency_ps=1))
    f = window_features(g, W3)
    assert f["n_outcomes"].tolist() == [1, 0, 0] and f["success_rate"].iloc[0] == 1.0   # first available
