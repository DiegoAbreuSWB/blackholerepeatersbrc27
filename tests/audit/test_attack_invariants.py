"""Audit A5 — QBHA invariants checked by instrumented runs (complements tests/test_black_hole_attack.py).

* intensity 0 is bit-identical to no attack (with and without per-request common random numbers);
* intensity 1 sabotages every eligible swap and nothing else; non-eligible requests are bit-identical;
* a source that is not a target, an attacker off the route, and an attack epoch that never starts are
  bit-identical to no attack;
* eligible success is non-increasing in intensity; non-eligible success does not depend on it;
* every logged malicious decision is on a route interior node whose target is the request source;
* no entanglement generation -> no swap, no attack decision, no delivery.
"""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.experiments.replication import Scenario, eligible_flags
from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import HardwareProfile
from qra.routing.hops import HopRouting

COLS = ["outcome", "latency_ps", "eg_success", "eg_fail", "swaps", "swaps_ok", "delivered", "n_fail_natural"]
HW = HardwareProfile(swap_success_prob=0.8)


def run(graph, pairs, policies, hw=HW, seed=4, **kw):
    ctrl, _ = run_sequence(RunSpec(graph, hw, pairs, seed=seed, policies=policies, **kw))
    return ctrl, pd.DataFrame(ctrl.results())


def same(a, b, rows=None):
    a = a if rows is None else a.loc[rows]
    b = b if rows is None else b.loc[rows]
    for c in COLS:
        assert list(a[c].fillna(-1)) == list(b[c].fillna(-1)), c


GRID = nx.convert_node_labels_to_integers(nx.grid_2d_graph(3, 3), ordering="sorted")
CENTER = 4


def grid_pairs(rng, n=40):
    nodes = [v for v in GRID if v != CENTER]
    return [tuple(int(x) for x in rng.choice(nodes, 2, replace=False)) for _ in range(n)]


@pytest.mark.parametrize("crn", [None, 40])
def test_intensity_zero_is_bit_identical_to_no_attack(crn):
    pairs = grid_pairs(np.random.default_rng(1))
    pol = {CENTER: dict(variant="abort", targets=frozenset({"n0", "n2", "n6"}), intensity=0.0, seed=3)}
    _, base = run(GRID, pairs, {}, reseed_modulo=crn)
    ctrl, att = run(GRID, pairs, pol, reseed_modulo=crn)
    same(base, att)
    assert att.triggered.sum() == 0
    log = pd.DataFrame(ctrl.tl.qra_ctx.policies[f"n{CENTER}"].log)
    assert len(log) > 0 and log.eligible.any() and not log.decided.any()   # the attacker did see eligible swaps


def test_intensity_one_sabotages_all_and_only_eligible_swaps():
    pairs = grid_pairs(np.random.default_rng(2), 60)
    targets = {"n0", "n2", "n6"}
    pol = {CENTER: dict(variant="abort", targets=frozenset(targets), intensity=1.0, seed=3)}
    _, base = run(GRID, pairs, {}, reseed_modulo=60)
    ctrl, att = run(GRID, pairs, pol, reseed_modulo=60)
    log = pd.DataFrame(ctrl.tl.qra_ctx.policies[f"n{CENTER}"].log)
    assert (log.decided == log.eligible).all() and log.decided.sum() > 0
    assert set(log[log.decided].initiator) <= targets
    # requests whose source is not a target are bit-identical to the no-attack run (CRN per request)
    nontarget = att.index[~att.src.map(lambda s: f"n{s}" in targets)]
    same(base, att, nontarget)
    # static eligibility (analysis) vs runtime eligibility (protocol)
    scn = Scenario("grid", 0, 9, 0, GRID, [CENTER], {CENTER: 0}, pairs, 0)
    static_targets = {CENTER: None}
    elig_static = []
    routing = HopRouting(GRID)
    for a_, b_ in pairs:
        rt = routing.route(a_, b_)
        elig_static.append(int(CENTER in rt[1:-1] and f"n{a_}" in targets))
    assert ((att.eligible_swaps > 0).astype(int) <= pd.Series(elig_static)).all()     # runtime ⊆ static
    assert (att[(pd.Series(elig_static) == 1) & (att.eligible_swaps > 0)].outcome == "FAIL_SWAP").all()
    assert scn and static_targets


def test_source_not_target_offroute_and_never_started_epoch_are_identical():
    rng = np.random.default_rng(3)
    pairs = [p for p in grid_pairs(rng, 80) if p[0] != 8][:40]      # node 8 never initiates a request
    _, base = run(GRID, pairs, {}, reseed_modulo=40)
    # (i) target is a node that never initiates a request (it may still be a destination)
    srcs = {f"n{s}" for s, _ in pairs}
    never = "n8"
    assert never not in srcs and any(d == 8 for _, d in pairs)
    _, a1 = run(GRID, pairs, {CENTER: dict(variant="abort", targets=frozenset({never}), intensity=1.0, seed=3)},
                reseed_modulo=40)
    same(base, a1)
    # (ii) attack epoch after the last request
    _, a2 = run(GRID, pairs, {CENTER: dict(variant="abort", targets=frozenset(srcs), intensity=1.0, seed=3)},
                reseed_modulo=40, attack_from_request=10**6)
    same(base, a2)
    # (iii) attacker on a node that no route uses as interior node (a corner of the path graph)
    path = nx.path_graph(5)
    pp = [(1, 4), (4, 1), (2, 4)] * 5
    _, b3 = run(path, pp, {}, reseed_modulo=15)
    _, a3 = run(path, pp, {0: dict(variant="abort", targets=frozenset({"n1", "n2", "n4"}), intensity=1.0, seed=3)},
                reseed_modulo=15)
    same(b3, a3)


def test_eligible_success_non_increasing_in_intensity():
    pairs = [(0, 2)] * 150 + [(2, 0)] * 150            # A-R-B; only source n0 is targeted
    rates_t, rates_nt = [], []
    for i in (0.0, 0.25, 0.5, 0.75, 1.0):
        _, df = run(nx.path_graph(3), pairs, {1: dict(variant="abort", targets=frozenset({"n0"}), intensity=i, seed=5)},
                    reseed_modulo=300, swap_failure_budget=2)
        rates_t.append((df.iloc[:150].outcome == "SUCCESS").mean())
        rates_nt.append((df.iloc[150:].outcome == "SUCCESS").mean())
    assert all(a >= b for a, b in zip(rates_t, rates_t[1:])), rates_t
    assert rates_t[0] > 0.8 and rates_t[-1] == 0.0
    assert len(set(rates_nt)) == 1, rates_nt                # non-target traffic: unchanged (CRN)


def test_logged_decisions_match_route_and_target():
    g = nx.convert_node_labels_to_integers(nx.barabasi_albert_graph(14, 2, seed=7), ordering="sorted")
    rng = np.random.default_rng(9)
    pairs = [tuple(int(x) for x in rng.choice(14, 2, replace=False)) for _ in range(60)]
    hubs = sorted(g.degree, key=lambda kv: -kv[1])[:3]
    targets = {h: int(rng.choice([v for v in g if v != h])) for h, _ in hubs}
    pols = {h: dict(variant="abort", targets=frozenset({f"n{t}"}), intensity=1.0, seed=h) for h, t in targets.items()}
    ctrl, df = run(g, pairs, pols, reseed_modulo=60)
    routing = HopRouting(g)
    for h, t in targets.items():
        log = pd.DataFrame(ctrl.tl.qra_ctx.policies[f"n{h}"].log)
        for _, e in log[log.decided].iterrows():
            src, dst = pairs[int(e.request_id)]
            assert e.initiator == f"n{src}" == f"n{t}"
            assert h in routing.route(src, dst)[1:-1]
    # analysis-side flag (replication.eligible_flags) agrees with the runtime definition
    scn = Scenario("ba", 2, 14, 0, g, list(targets), targets, pairs, 0)
    flags = eligible_flags(scn, routing)
    assert ((df.eligible_swaps > 0).astype(int) <= pd.Series(flags)).all()
    assert ((df.triggered > 0).astype(int) <= pd.Series(flags)).all()


def test_no_entanglement_generation_means_no_swap_no_attack():
    hw = HardwareProfile(memory_efficiency=0.0, generation_model="photonic")
    ctrl, df = run(nx.path_graph(3), [(0, 2)] * 4, {1: dict(variant="abort", targets=frozenset({"n0"}),
                                                          intensity=1.0, seed=1)}, hw=hw)
    assert (df.outcome == "TIMEOUT").all() and df.swaps.sum() == 0 and df.delivered.sum() == 0
    assert df.eg_success.sum() == 0
    assert len(ctrl.tl.qra_ctx.policies["n1"].log) == 0
