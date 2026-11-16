"""GATE 2 — chained swaps A—R1—…—Rk—B in the full SeQUeNCe stack (3, 4 and 5 links)."""
from __future__ import annotations

import networkx as nx
import pytest

from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import HardwareProfile
from qra.quantum.oracle import werner_swap_fidelity


def swap_partners(path_names, owner):
    """Independent re-derivation of SeQUeNCe's nested (doubling) swapping partners."""
    reduced = list(path_names)
    while reduced.index(owner) % 2 == 0:
        reduced = [n for i, n in enumerate(reduced) if i % 2 == 0 or i == len(reduced) - 1]
    i = reduced.index(owner)
    return reduced[i - 1], reduced[i + 1]


def chain_fidelity(f0, links):
    f = f0
    for _ in range(links - 1):
        f = werner_swap_fidelity(f, f0)
    return f


def run_chain(links, hw=HardwareProfile(), n_req=6, seed=5, **kw):
    g = nx.path_graph(links + 1)
    pairs = [(0, links)] * n_req
    kw.setdefault("swap_failure_budget", None)
    return run_sequence(RunSpec(g, hw, pairs, seed=seed, **kw), trace=True)


@pytest.mark.parametrize("links", [3, 4, 5])
def test_chain_ideal_state_and_order(links):
    ctrl, tr = run_chain(links)
    df = tr.dataframe()
    names = [f"n{i}" for i in range(links + 1)]
    for st in ctrl.results():
        assert st["outcome"] == "SUCCESS"
        assert st["del_F_phi_plus"] == pytest.approx(1.0) and st["del_concurrence"] == pytest.approx(1.0)
        ev = df[df.request_id == st["rid"]].sort_values("event_id")
        es = ev[ev.event == "ES_A"]
        # exactly one swap per interior node (ideal, p_swap = 1); at least one elementary pair per link.
        # Extra pairs appear because SeQUeNCe regenerates links on memories freed by earlier swaps while
        # the remaining swaps are pending; they are never used and are discarded at teardown (wasted).
        assert sorted(es.node) == names[1:-1]
        assert st["eg_success"] >= links
        for _, e in es.iterrows():
            left, right = swap_partners(names, e.node)
            assert {e.left_node, e.right_node} == {left, right}
            # both inputs present (F = 1 w.r.t. the designated partners) and the ends not yet entangled
            assert e.pre_left_F_phi_plus == pytest.approx(1) and e.pre_right_F_phi_plus == pytest.approx(1)
            assert e.pre_ends_concurrence < 1e-12
            # the swap happens only after the pairs it consumes exist
            prior = ev[(ev.event_id < e.event_id)]
            assert ((prior.event == "EG_SUCCESS") | (prior.event == "ES_B")).any()
        # the last swap is the one between the two end nodes
        last = es.iloc[-1]
        assert {last.left_node, last.right_node} == {names[0], names[-1]}
        assert st["t_done"] >= ev[ev.event == "ES_B"].t_ps.max()


@pytest.mark.parametrize("links", [2, 3, 4, 5])
@pytest.mark.parametrize("f0", [0.95, 0.85])
def test_chain_werner_fidelity_propagation(links, f0):
    ctrl, _ = run_chain(links, HardwareProfile(raw_fidelity=f0), n_req=3)
    expected = chain_fidelity(f0, links)
    for st in ctrl.results():
        assert st["outcome"] == "SUCCESS"
        assert st["del_F_phi_plus"] == pytest.approx(expected, abs=1e-9)
        # SeQUeNCe's label follows the heuristic product rule (degradation = 1 here), not the state
        assert st["del_label_fidelity"] == pytest.approx(f0 ** links, abs=1e-12)


def test_latency_grows_with_links():
    lat = {}
    for links in (2, 3, 4, 5):
        ctrl, _ = run_chain(links, n_req=10, seed=21)
        lat[links] = sum(s["latency_ps"] for s in ctrl.results()) / 10
    assert lat[2] < lat[3] < lat[5] and lat[4] < lat[5]


def test_classical_messages_arrive_after_channel_delay():
    ctrl, tr = run_chain(4, n_req=4)
    df = tr.dataframe()
    hop_ps = 5 * 10**6  # 1 km at 2e8 m/s
    for _, b in df[df.event == "ES_B"].iterrows():
        a = df[(df.event == "ES_A") & (df.node == b.src) & (df.request_id == b.request_id) & (df.t_ps <= b.t_ps)].iloc[-1]
        hops = abs(int(b.node[1:]) - int(b.src[1:]))
        assert b.t_ps - a.t_ps == hops * hop_ps


def test_intermediate_swap_failure_breaks_chain():
    ctrl, tr = run_chain(4, n_req=5, swap_failure_budget=1, node_swap_prob={2: 0.0})
    for st in ctrl.results():
        assert st["outcome"] == "FAIL_SWAP" and st["delivered"] == 0 and st["n_fail_natural"] == 1


def test_repeater_down_gives_no_delivery():
    g = nx.path_graph(4)
    ctrl, _ = run_sequence(RunSpec(g, HardwareProfile(), [(0, 3)] * 3, seed=1, faults=[(0, 1, True)]))
    for st in ctrl.results():
        assert st["delivered"] == 0 and st["outcome"] in ("REJECTED", "TIMEOUT")


def test_repeater_down_after_approval_times_out():
    g = nx.path_graph(4)
    # first request is approved within ~1 ms; R2 goes down right after approval
    ctrl, _ = run_sequence(RunSpec(g, HardwareProfile(), [(0, 3)], seed=1, faults=[(10**6 + 10**6 - 1, 2, True)],
                                   swap_failure_budget=None))
    st = ctrl.results()[0]
    assert st["delivered"] == 0 and st["outcome"] in ("TIMEOUT", "REJECTED")


def test_memory_cutoff_shorter_than_protocol_prevents_delivery():
    hw = HardwareProfile(memory_cutoff_s=5e-6)   # 5 us < one Barrett-Kok attempt over 1 km
    ctrl, _ = run_chain(4, hw, n_req=3, swap_failure_budget=None)
    for st in ctrl.results():
        assert st["delivered"] == 0 and st["outcome"] == "TIMEOUT"


def test_memory_cutoff_longer_than_protocol_allows_delivery():
    hw = HardwareProfile(memory_cutoff_s=0.5)
    ctrl, _ = run_chain(4, hw, n_req=3)
    assert all(st["outcome"] == "SUCCESS" for st in ctrl.results())


def test_insufficient_memory_is_rejected_not_failed():
    hw = HardwareProfile(memo_size=1)   # interior routers need 2 memories per reservation
    ctrl, _ = run_chain(3, hw, n_req=3)
    for st in ctrl.results():
        assert st["outcome"] == "REJECTED" and st["approved"] is False
