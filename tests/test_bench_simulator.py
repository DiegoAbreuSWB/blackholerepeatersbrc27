"""Simulator options of the IDS benchmark: explicit routes (source routing through RSVP) and benign fault episodes.

Both are off by default (legacy identity is checked by scripts/audit/repro_subset.py and the MVP regression).
"""
from __future__ import annotations

import networkx as nx
import pytest

from qra.experiments.sequence_net import RouteMismatch, RunSpec, run_sequence
from qra.physical.params import load_profile

T_END = 10**15
BASE = dict(slot_ps=10**9, window_ps=10**9, record_events=True)


@pytest.fixture(scope="module")
def hw():
    return load_profile("configs/ideal.yaml").with_(swap_success_prob=1.0)


def test_explicit_route_is_followed_and_validated(hw):
    g = nx.cycle_graph(4)
    pairs = [(0, 2)] * 4
    ctrl, _ = run_sequence(RunSpec(g, hw, pairs, seed=1, routes=[None, [0, 3, 2], None, [0, 3, 2]], **BASE))
    res = ctrl.results()
    assert [r["path"] for r in res] == ["0-1-2", "0-3-2", "0-1-2", "0-3-2"]
    assert [r["route"] for r in res] == ["0-1-2", "0-3-2", "0-1-2", "0-3-2"]
    assert all(r["outcome"] == "SUCCESS" for r in res)
    # the swapping node of the explicitly routed requests is the one on the declared route
    swaps = {(e["request_id"], e["node"]) for e in ctrl.event_log if e["kind"] == "SWAP"}
    assert (1, "n3") in swaps and (0, "n1") in swaps and (1, "n1") not in swaps


def test_invalid_explicit_route_is_refused(hw):
    g = nx.cycle_graph(4)
    with pytest.raises(ValueError):
        run_sequence(RunSpec(g, hw, [(0, 2)], seed=1, routes=[[0, 2]], **BASE))          # not an edge
    with pytest.raises(ValueError):
        run_sequence(RunSpec(g, hw, [(0, 2)], seed=1, routes=[[0, 1, 2], [0, 3, 2]], **BASE))   # length


def test_route_mismatch_is_detected(hw, monkeypatch):
    import qra.experiments.sequence_net as sn
    monkeypatch.setattr(sn, "install_explicit_routes", lambda ctrl, routes: None)   # routing ignored
    with pytest.raises(RouteMismatch):
        run_sequence(RunSpec(nx.cycle_graph(4), hw, [(0, 2)], seed=1, routes=[[0, 3, 2]],
                             prune_unused_links=False, **BASE))


def test_benign_swap_failure_fails_every_request_through_the_node(hw):
    g = nx.path_graph(3)
    f = dict(node=1, kind="swap_fail", prob=1.0, t_on_ps=0, t_off_ps=T_END, seed=3)
    ctrl, _ = run_sequence(RunSpec(g, hw, [(0, 2)] * 3, seed=1, benign_faults=[f], **BASE))
    assert [r["outcome"] for r in ctrl.results()] == ["FAIL_SWAP"] * 3
    assert all(r["n_fail_natural"] == 2 and r["n_fail_malicious"] == 0 for r in ctrl.results())
    assert len(ctrl.benign_log) == 6 and all(b["hit"] for b in ctrl.benign_log)
    # no attack bookkeeping: these are not malicious actions
    assert not any(e["g0_executed"] for e in ctrl.event_log if e["kind"] == "SWAP")


def test_benign_gate_degradation_depolarizes_with_the_declared_probability(hw):
    g = nx.path_graph(3)
    for p, f_expected in ((1.0, 0.25), (0.4, 0.7)):
        f = dict(node=1, kind="gate_depol", prob=p, t_on_ps=0, t_off_ps=T_END)
        ctrl, _ = run_sequence(RunSpec(g, hw, [(0, 2)] * 2, seed=1, benign_faults=[f], **BASE))
        assert [round(r["del_F_phi_plus"], 9) for r in ctrl.results()] == [f_expected] * 2


def test_benign_fault_outside_its_episode_changes_nothing(hw):
    g = nx.path_graph(3)
    pairs = [(0, 2)] * 3
    ref, _ = run_sequence(RunSpec(g, hw, pairs, seed=1, **BASE))
    late = dict(node=1, kind="swap_fail", prob=1.0, t_on_ps=T_END - 1, t_off_ps=T_END)
    got, _ = run_sequence(RunSpec(g, hw, pairs, seed=1, benign_faults=[late], **BASE))
    assert got.results() == ref.results() and got.benign_log == []


def test_benign_draws_do_not_perturb_other_streams():
    """With p_swap < 1 the node's natural coins are drawn as without the fault: a fault of probability 0 that is
    active all run gives exactly the reference results."""
    hw = load_profile("configs/ideal.yaml").with_(swap_success_prob=0.7)
    g = nx.path_graph(4)
    pairs = [(0, 3)] * 6
    ref, _ = run_sequence(RunSpec(g, hw, pairs, seed=5, **BASE))
    zero = dict(node=1, kind="swap_fail", prob=0.0, t_on_ps=0, t_off_ps=T_END, seed=9)
    got, _ = run_sequence(RunSpec(g, hw, pairs, seed=5, benign_faults=[zero], **BASE))
    assert got.results() == ref.results()
    assert got.benign_log and not any(b["hit"] for b in got.benign_log)


def test_unknown_benign_kind_is_refused(hw):
    with pytest.raises(ValueError):
        run_sequence(RunSpec(nx.path_graph(3), hw, [(0, 2)], seed=1,
                             benign_faults=[dict(node=1, kind="melt", prob=0.5, t_on_ps=0, t_off_ps=1)], **BASE))


# ---------------------------------------------------------------------------------------------
# Exposure design of the benchmark campaigns (configs/benchmark)
# ---------------------------------------------------------------------------------------------
def _pilot_variants(**traffic):
    import copy
    from qra.framework import spec
    s = copy.deepcopy(spec.load_spec("configs/benchmark/pilot_main.yaml"))
    s["traffic"].update(traffic)
    s["seeds"] = [1000]
    s["hardware"] = [{"profile": "configs/ideal.yaml", "overrides": {"swap_success_prob": 0.8}}]
    return spec.expand_campaign(s)


@pytest.mark.parametrize("target_dest", ["uniform", "via_attacker"])
def test_condition_twins_share_traffic_and_placement(target_dest):
    from qra.framework import runner
    res = _pilot_variants(target_share=1 / 3, target_dest=target_dest)
    by = {}
    for r in res:
        key = (r["topology"]["family"], r["seed"])
        setup = runner.build_run(r)
        by.setdefault(key, []).append((r["attack"]["condition"], setup))
    for key, twins in by.items():
        ref = twins[0][1]
        assert len(twins) == 5, key
        for cond, st in twins[1:]:
            assert st["pairs"] == ref["pairs"], (key, cond)
            assert list(st["issue_times"]) == list(ref["issue_times"]), (key, cond)
            assert st["attackers"] == ref["attackers"] and st["targets"] == ref["targets"], (key, cond)


def test_via_attacker_destinations_route_every_target_request_through_the_attacker():
    from qra.framework import runner, topologies
    for r in _pilot_variants(target_share=1 / 3, target_dest="via_attacker"):
        if r["attack"]["condition"] != "abort":
            continue
        st = runner.build_run(r)
        a = st["attackers"][0]
        tgt = st["targets"][a]
        own = [route for (s, _d), route in zip(st["pairs"], st["routes"]) if s == tgt]
        assert len(own) > 0.2 * len(st["pairs"])
        assert all(a in topologies.interior_nodes(route) for route in own)


def test_split_cycle_is_configurable_and_not_part_of_the_scenario_id():
    import copy
    from qra.framework import runner, spec
    s = copy.deepcopy(spec.load_spec("configs/benchmark/pilot_main.yaml"))
    s["seeds"] = [2000, 2001, 2002, 2003, 2004]
    s["hardware"] = [{"profile": "configs/ideal.yaml", "overrides": {"swap_success_prob": 0.8}}]
    base = spec.expand_campaign(s)
    s["split_cycle"] = ["train", "val", "test", "test"]
    cyc = spec.expand_campaign(s)
    assert [spec.scenario_id(r) for r in base] == [spec.scenario_id(r) for r in cyc]
    seeds = [2000, 2001, 2002, 2003, 2004]
    got = {int(r["seed"]): runner.assign_split(r, seeds) for r in cyc}
    assert got == {2000: "train", 2001: "val", 2002: "test", 2003: "test", 2004: "train"}
    assert {int(r["seed"]): runner.assign_split(r, seeds) for r in base}[2001] == "test"     # legacy cycle
