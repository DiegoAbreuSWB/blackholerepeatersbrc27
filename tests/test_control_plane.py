"""Closed-loop control plane (src/qra/control): physics of verification pairs, legacy equivalence, causality,
message handling and the mitigation loop (docs/sbrc/01_architecture.md)."""
from __future__ import annotations

import subprocess
import sys

import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.control import detector, verify
from qra.control.channel import ChannelConfig
from qra.control.plane import ControlConfig, run_controlled
from qra.control.policy import PolicyConfig
from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.framework import topologies, traffic
from qra.physical.params import load_profile
from qra.quantum.bell import bell_dm

PS = 10**12


# ---------------------------------------------------------------------------------------------
# verification pairs
# ---------------------------------------------------------------------------------------------
def test_phi_plus_correlators_and_frame():
    rho = bell_dm("phi+")
    assert verify.correlator(rho, "XX") == pytest.approx(1.0)
    assert verify.correlator(rho, "YY") == pytest.approx(-1.0)
    assert verify.correlator(rho, "ZZ") == pytest.approx(1.0)
    for b in verify.BASES:   # every sampled outcome of |Phi+> agrees with the basis sign
        for u in np.linspace(0, 0.999, 11):
            m1, m2 = verify.sample_bits(rho, b, u)
            assert verify.agrees(b, m1, m2) == 1
    psi = bell_dm("psi-")   # a wrong frame would be visible: <XX> = <YY> = <ZZ> = -1
    assert verify.correlator(psi, "XX") == pytest.approx(-1.0)
    assert verify.correlator(psi, "ZZ") == pytest.approx(-1.0)


def test_classically_correlated_state_has_no_xx_yy_correlation():
    rho = np.zeros((4, 4), dtype=complex)
    rho[0, 0] = rho[3, 3] = 0.5          # (|00><00| + |11><11|) / 2: what a Z x Z measurement leaves
    assert verify.correlator(rho, "XX") == pytest.approx(0.0, abs=1e-12)
    assert verify.correlator(rho, "YY") == pytest.approx(0.0, abs=1e-12)
    assert verify.correlator(rho, "ZZ") == pytest.approx(1.0)
    rng = np.random.default_rng(0)
    agree = [verify.agrees("XX", *verify.sample_bits(rho, "XX", u)) for u in rng.random(4000)]
    assert abs(np.mean(agree) - 0.5) < 0.03


def test_verification_plan_budgets_are_nested_and_independent_of_routes():
    a = verify.VerificationPlan.draw(500, 0.2, seed=7)
    b = verify.VerificationPlan.draw(500, 1.0, seed=7)
    assert (a.designated <= b.designated).all() and b.designated.all()
    assert (a.basis == b.basis).all()
    assert 0.12 < a.designated.mean() < 0.28


# ---------------------------------------------------------------------------------------------
# evidence store
# ---------------------------------------------------------------------------------------------
def _line(n=5):
    return nx.path_graph(n)


def test_parity_exists_only_after_both_measurements():
    st = detector.EvidenceStore(_line())
    st.ingest("REQ_ISSUED", dict(rid=0, src=0, dst=4, route_version=0, requested_route=[0, 1, 2, 3, 4]), 10, msg_id=0)
    st.ingest("PATH_CONFIRMED", dict(rid=0, approved=True, confirmed_path=[0, 1, 2, 3, 4]), 20, msg_id=1)
    st.ingest("MEAS_RESULT", dict(rid=0, measurer=0, basis="YY", bit=0, t_measured=25), 30, msg_id=2)
    assert len(st.streams["parity"]) == 0
    st.ingest("MEAS_RESULT", dict(rid=0, measurer=4, basis="YY", bit=1, t_measured=25), 45, msg_id=3)
    par = st.streams["parity"]
    assert len(par) == 1 and par.t[0] == 45 and par.y[0] == 1     # YY parity -1 agrees with |Phi+>


def test_duplicate_messages_are_ignored():
    st = detector.EvidenceStore(_line())
    st.ingest("REQ_ISSUED", dict(rid=0, src=0, dst=4, route_version=0, requested_route=[0, 1, 2, 3, 4]), 10, msg_id=0)
    for _ in range(3):
        st.ingest("SWAP_REPORT", dict(rid=0, node=2, success=False), 20, msg_id=5)
    assert len(st.streams["report"]) == 1 and st.n_duplicates == 2


def test_report_before_issue_waits_for_the_request():
    st = detector.EvidenceStore(_line())
    st.ingest("SWAP_REPORT", dict(rid=3, node=2, success=False), 20, msg_id=1)
    assert len(st.streams["report"]) == 0
    st.ingest("REQ_ISSUED", dict(rid=3, src=0, dst=4, route_version=0, requested_route=[0, 1, 2, 3, 4]), 25, msg_id=2)
    rep = st.streams["report"]
    assert len(rep) == 1 and rep.t[0] == 25 and rep.src[0] == 0


def test_statistic_at_t_ignores_later_messages():
    g = _line()
    st = detector.EvidenceStore(g)
    rng = np.random.default_rng(1)
    t = 0
    msgs = []
    for rid in range(200):
        t += int(rng.integers(1, 5)) * PS // 10
        route = [0, 1, 2, 3, 4]
        msgs.append(("REQ_ISSUED", dict(rid=rid, src=0, dst=4, route_version=0, requested_route=route), t))
        msgs.append(("PATH_CONFIRMED", dict(rid=rid, approved=True, confirmed_path=route), t + 1))
        bad = rid > 120 and rng.random() < 0.8
        msgs.append(("SWAP_REPORT", dict(rid=rid, node=2, success=not bad), t + 2))
        msgs.append(("OUTCOME", dict(rid=rid, outcome="FAIL_SWAP" if bad else "SUCCESS", t_known=t + 3), t + 3))
    t_dec = msgs[len(msgs) * 3 // 4][2]
    before = []
    for k, (kind, p, ta) in enumerate(msgs):
        if ta >= t_dec and not before:
            before = [st.stat(s, t_dec, 20 * PS) for s in detector.STREAMS]
        st.ingest(kind, p, ta, msg_id=k)
    after = [st.stat(s, t_dec, 20 * PS) for s in detector.STREAMS]
    assert before == after


# ---------------------------------------------------------------------------------------------
# simulations
# ---------------------------------------------------------------------------------------------
def _grid():
    return nx.convert_node_labels_to_integers(nx.grid_2d_graph(3, 4), ordering="sorted")


def _spec(n=60, attack=None, t_on=5, t_off=25, seed=11, graph=None, target=4, att=5, dests=None, share=None):
    g = graph if graph is not None else _grid()
    hw = load_profile("configs/ideal.yaml").with_(swap_success_prob=0.8)
    rng = np.random.default_rng(5)
    times = traffic.poisson_issue_times(n, 2.0, rng, t0_ps=10**6)
    if share is None:
        pairs = traffic.sample_pairs(g, n, rng)
    else:
        pairs = traffic.pairs(dict(pair_distribution="hot_target", n_requests=n, target_share=share), g, rng,
                              target=target, dest_sets={target: dests})
    pol = {} if attack is None else {att: dict(variant=attack, targets=frozenset({f"n{target}"}), targeted=True,
                                               target_role="initiator", intensity=1.0, seed=3,
                                               report_success=attack == "operation")}
    return RunSpec(g, hw, pairs, seed=seed, policies=pol, window_ps=PS, signalling="causal", issue_times_ps=times,
                   attack_start_ps=t_on * PS, attack_end_ps=t_off * PS, record_events=True)


def test_monitor_mode_reproduces_the_legacy_run_bit_for_bit():
    c1, _ = run_sequence(_spec(attack="abort"))
    c2, plane = run_controlled(_spec(attack="abort"), ControlConfig(policy=PolicyConfig(mode="monitor"), budget=0.5,
                                                                    verify_seed=1))
    assert c1.results() == c2.results()
    assert c1.swap_log == c2.swap_log
    assert len(plane.store.streams["parity"]) > 0


def test_offline_replay_reproduces_online_statistics():
    _, plane = run_controlled(_spec(attack="abort"), ControlConfig(policy=PolicyConfig(mode="monitor"), budget=0.5,
                                                                   verify_seed=1))
    st = detector.replay(plane.graph, plane.received)
    for row in plane.policy.epochs[::3]:
        for s in detector.STREAMS:
            assert st.stat(s, row["t_ps"], plane.cfg.policy.window_ps) == pytest.approx(row[f"stat_{s}"], abs=1e-12)


@pytest.fixture(scope="module")
def closed_loop():
    g = _grid()
    target, att = 4, 5
    dests = topologies.destinations_via(g, target, att)
    sp = lambda: _spec(n=160, attack="abort", t_on=20, t_off=70, graph=g, target=target, att=att,  # noqa: E731
                       dests=dests, share=1 / 3)
    thr = {"outcome": 12.0, "report": 12.0, "parity": 12.0}
    out = {}
    for mode in ("monitor", "respond"):
        ctrl, plane = run_controlled(sp(), ControlConfig(policy=PolicyConfig(mode=mode, thresholds=thr), budget=0.2,
                                                         verify_seed=1, attackers=(att,)))
        rq = pd.DataFrame(ctrl.results()).join(pd.DataFrame.from_dict(plane.meta, orient="index"), on="rid")
        out[mode] = (ctrl, plane, rq)
    return target, att, out


def test_closed_loop_detects_localizes_and_reroutes(closed_loop):
    target, att, out = closed_loop
    ctrl, plane, rq = out["respond"]
    rules = list(plane.rules.values())
    assert rules and rules[0]["node"] == att
    t_install = rules[0]["installed"][target]
    assert t_install > rules[0]["t_cmd"]                       # the command takes time to reach the source
    assert rules[0]["acks"][target] > t_install                # and the acknowledgement to come back
    tgt = rq[(rq.src == target) & np.array([att in r[1:-1] for r in rq.default_route])]
    after = tgt[tgt.t_issue > t_install]
    assert len(after) and after.rerouted.all()
    assert not any(str(att) in p.split("-")[1:-1] for p in after.path.dropna())   # executed path avoids the attacker
    assert after.triggered.sum() == 0                          # no malicious action on the protected flow
    assert rules[0]["t_verified"] is not None and rules[0]["t_verified"] > t_install


def test_attack_stays_active_and_monitor_twin_never_acts(closed_loop):
    target, att, out = closed_loop
    ctrl_m, plane_m, rq_m = out["monitor"]
    assert all(not r["installed"] for r in plane_m.rules.values())
    assert plane_m.would_send and not any(m["kind"] == "ROUTE_RULE" for m in plane_m.channel.log)
    tgt = rq_m[(rq_m.src == target) & np.array([att in r[1:-1] for r in rq_m.default_route])]
    t_cmd = plane_m.rules[0]["t_cmd"]
    late = tgt[(tgt.t_issue > t_cmd) & (tgt.t_issue < 70 * PS)]
    assert late.triggered.sum() > 0                            # without response the attack keeps hitting the flow
    assert ctrl_m.tl.qra_ctx.attack_end_ps == 70 * PS


def test_identical_until_first_route_change(closed_loop):
    _, _, out = closed_loop
    rq_m, rq_r = out["monitor"][2], out["respond"][2]
    t0 = out["respond"][1].rules[0]["installed"][min(out["respond"][1].rules[0]["installed"])]
    cols = ["rid", "outcome", "route", "path", "triggered"]
    early_m = rq_m[rq_m.t_done < t0][cols].reset_index(drop=True)
    early_r = rq_r[rq_r.t_done < t0][cols].reset_index(drop=True)
    pd.testing.assert_frame_equal(early_m, early_r)


def test_false_alarm_rule_on_innocent_node_is_recorded():
    thr = {"outcome": 0.5, "report": 0.5, "parity": 0.5}   # absurdly low: alarms on clean traffic
    _, plane = run_controlled(_spec(n=80, attack=None), ControlConfig(policy=PolicyConfig(mode="respond",
                                                                                         thresholds=thr), budget=0.2))
    acts = pd.DataFrame(plane.policy.actions)
    assert (acts.action == "alarm").any()
    # any rule issued on a clean network is an intervention on an innocent node; it is installed and acknowledged
    for r in plane.rules.values():
        assert r["installed"] and r["acks"]


def test_no_alternative_route_is_flagged_and_keeps_the_default():
    g = topologies.r1r2_graph()
    hub, src = topologies.R1R2_HUB, topologies.R1R2_SOURCE
    sp = _spec(n=120, attack="abort", t_on=10, t_off=55, graph=g, target=src, att=hub, dests=(4, 5, 6), share=0.5)
    thr = {"outcome": 10.0, "report": 10.0, "parity": 10.0}
    ctrl, plane = run_controlled(sp, ControlConfig(policy=PolicyConfig(mode="respond", thresholds=thr), budget=0.2,
                                                   attackers=(hub,)))
    rq = pd.DataFrame(ctrl.results()).join(pd.DataFrame.from_dict(plane.meta, orient="index"), on="rid")
    rule = [r for r in plane.rules.values() if r["node"] == hub]
    assert rule, plane.policy.actions
    t_inst = rule[0]["installed"].get(src)
    after = rq[(rq.src == src) & (rq.t_issue > t_inst)]
    assert len(after) and after.no_alternative.all() and not after.rerouted.any()
    assert all(str(hub) in r.split("-")[1:-1] for r in after.route)


def test_channel_jitter_duplicates_and_report_suppression():
    g = _grid()
    target, att = 4, 5
    dests = topologies.destinations_via(g, target, att)
    sp = _spec(n=100, attack="abort", t_on=10, t_off=45, graph=g, target=target, att=att, dests=dests, share=1 / 3)
    chan = ChannelConfig(jitter_ps=5 * 10**9, duplicate=0.2, seed=3)
    ctrl, plane = run_controlled(sp, ControlConfig(policy=PolicyConfig(mode="monitor"), channel=chan, budget=0.5,
                                                   attackers=(att,), report_policy="suppress"))
    assert plane.store.n_duplicates > 0
    log = pd.DataFrame(plane.channel.log)
    assert (log["copy"] > 0).any()
    late = log[log["copy"] == 0]
    assert (late.t_arrival - late.t_sent > plane.channel.cfg.collection_ps).any()     # jitter on top of the delay
    # the attacker withholds exactly the reports of the swaps it sabotaged; its other reports arrive (once each)
    swaps = [r for r in ctrl.swap_log if r["node"] == f"n{att}" and r["request_id"] is not None]
    assert len(plane.suppressed) == sum(bool(r["triggered"]) for r in swaps) > 0
    got = {m["msg_id"] for m in plane.received if m["kind"] == "SWAP_REPORT" and m["payload"]["node"] == att}
    assert len(got) == len(swaps) - len(plane.suppressed)
    st = detector.replay(plane.graph, plane.received)       # out-of-order arrivals replay to the same store
    assert len(st.streams["report"]) == len(plane.store.streams["report"])


def test_lost_commands_are_retransmitted_until_acknowledged():
    g = _grid()
    target, att = 4, 5
    dests = topologies.destinations_via(g, target, att)
    sp = _spec(n=160, attack="abort", t_on=20, t_off=70, graph=g, target=target, att=att, dests=dests, share=1 / 3)
    thr = {"outcome": 12.0, "report": 12.0, "parity": 12.0}
    chan = ChannelConfig(loss=0.3, seed=5)
    _, plane = run_controlled(sp, ControlConfig(policy=PolicyConfig(mode="respond", thresholds=thr), channel=chan,
                                                budget=0.2, attackers=(att,)))
    log = pd.DataFrame(plane.channel.log)
    assert log["lost"].any()
    rule = plane.rules[0]
    assert set(rule["installed"]) <= set(rule["acks"]) or len(rule["acks"]) >= 1
    assert target in rule["installed"]


def test_legacy_generation_never_imports_the_control_package():
    code = ("import sys; import qra.framework.runner, qra.experiments.sequence_net; "
            "print(any(m.startswith('qra.control') for m in sys.modules))")
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    assert out.stdout.strip() == "False"


def test_offline_policy_replay_reproduces_online_decisions(closed_loop):
    """The monitor run's decisions (alarm, localization, would-be rule, re-baselining) are reproduced offline from its
    received messages by the same policy code: the view replays of the analysis are the online controller."""
    from qra.control.policy import Policy
    _, _, out = closed_loop
    _, plane, _ = out["monitor"]
    st = detector.replay(plane.graph, plane.received)
    pol = Policy(plane.cfg.policy, st, plane.graph, lambda *a: None)
    for row in plane.policy.epochs:
        pol.step(row["t_ps"])
    assert pol.actions == plane.policy.actions
    assert [r["alarm"] for r in pol.epochs] == [r["alarm"] for r in plane.policy.epochs]
    assert plane.policy.t_reset is not None        # the would-be rule re-baselined the statistics


def test_vectorized_rising_counts():
    """The calibration's vectorized rising-edge counts equal the direct count for every candidate threshold."""
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("calibrate", Path(__file__).resolve().parents[1] / "scripts" / "sbrc"
                                                  / "calibrate.py")
    cal = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cal)
    rng = np.random.default_rng(3)
    series = [np.round(np.cumsum(rng.normal(0, 1, 200)).clip(0), 1) for _ in range(5)] + [np.zeros(10)]
    cand = cal._candidates(series)
    fast = cal.rising_counts(series, cand)
    slow = np.array([sum(cal.rising(s >= c) for s in series) for c in cand])
    assert (fast == slow).all()

