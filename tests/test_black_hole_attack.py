"""GATE 4 — QBHA acts through the protocol, on a repeater on the route, with separate ground truth."""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
import pytest
from scipy.stats import binomtest

from qra.attacks.qbha import select_attackers, select_targets
from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import HardwareProfile

A, R, B = 0, 1, 2


def run(policies, pairs, hw=HardwareProfile(), seed=3, trace=False, **kw):
    spec = RunSpec(nx.path_graph(3), hw, pairs, seed=seed, policies=policies, **kw)
    ctrl, tr = run_sequence(spec, trace=trace)
    return ctrl, pd.DataFrame(ctrl.results()), tr


def pol(variant, targets=("n0",), **kw):
    return {R: dict(variant=variant, targets=frozenset(targets), seed=11, **kw)}


# ---------------------------------------------------------------------------------------------
# QBHA-abort
# ---------------------------------------------------------------------------------------------
def test_abort_blocks_target_requests_only():
    pairs = [(B, A)] * 5 + [(A, B)] * 5          # non-target first, then target (initiator n0)
    ctrl, df, tr = run(pol("abort"), pairs, trace=True)
    _, base, _ = run({}, pairs)
    nt, t = df.iloc[:5], df.iloc[5:]
    # non-target requests: identical to the no-attack run (same random streams up to this point)
    assert (nt.outcome == "SUCCESS").all()
    for col in ("outcome", "latency_ps", "eg_success", "eg_fail"):
        assert list(nt[col]) == list(base.iloc[:5][col])
    assert (nt.eligible_swaps == 0).all() and (nt.triggered == 0).all()
    # target requests: every eligible swap sabotaged, failures attributed to the attack
    assert (t.outcome == "FAIL_SWAP").all() and (t.delivered == 0).all()
    assert (t.n_fail_malicious == 2).all() and (t.n_fail_natural == 0).all()
    es = tr.dataframe().query("event == 'ES_A'")
    hit = es[es.qbha_triggered == True]  # noqa: E712
    assert len(hit) == 10 and (~hit.bsm_executed).all() and (hit.qbha_stage == "abort_before_bsm").all()
    # resources are consumed: the attacked node's memories are reset after the aborted swap
    assert hit.left_memo_reset.all() and hit.right_memo_reset.all()


def test_natural_failures_are_not_labelled_attacks():
    hw = HardwareProfile(swap_success_prob=0.5)
    pairs = [(A, B)] * 30
    _, df, _ = run({}, pairs, hw)
    assert df.n_fail_malicious.sum() == 0 and df.n_fail_natural.sum() > 0
    # attacker present but targeting someone else: still only natural failures
    _, df2, _ = run(pol("abort", targets=("n2",)), pairs, hw)
    assert df2.n_fail_malicious.sum() == 0 and df2.triggered.sum() == 0


def test_attacker_off_route_has_no_effect():
    g = nx.cycle_graph(6)    # route 0-1-2 (hops=2); attacker at node 4 is off-route
    pairs = [(0, 2)] * 6
    ctrl, tr = run_sequence(RunSpec(g, HardwareProfile(), pairs, seed=2,
                                    policies={4: dict(variant="abort", targets=frozenset({"n0"}), seed=1)}))
    df = pd.DataFrame(ctrl.results())
    assert (df.route == "0-1-2").all() and (df.outcome == "SUCCESS").all() and df.eligible_swaps.sum() == 0


def test_intensity_is_independent_of_physics():
    for p_swap in (1.0, 0.6):
        ctrl, df, _ = run(pol("abort", intensity=0.5), [(A, B)] * 60, HardwareProfile(swap_success_prob=p_swap),
                          swap_failure_budget=None)
        log = pd.DataFrame(ctrl.tl.qra_ctx.policies["n1"].log)
        el = log[log.eligible]
        assert binomtest(int(el.decided.sum()), len(el), 0.5).pvalue > 0.001


def test_untargeted_mode_affects_everyone_on_route():
    _, df, _ = run({R: dict(variant="abort", targeted=False, seed=2)}, [(A, B), (B, A)] * 3)
    assert (df.outcome == "FAIL_SWAP").all() and (df.n_fail_malicious > 0).all()


# ---------------------------------------------------------------------------------------------
# QBHA-operation
# ---------------------------------------------------------------------------------------------
def test_operation_report_failure_consumes_pairs_without_delivery():
    ctrl, df, tr = run(pol("operation"), [(A, B)] * 5, trace=True)
    assert (df.outcome == "FAIL_SWAP").all() and (df.n_fail_malicious == 2).all()
    es = tr.dataframe().query("event == 'ES_A'")
    assert (es.qbha_stage == "wrong_basis_measurement").all() and es.bsm_executed.all()
    # the wrong-basis measurement destroys the A-B correlations (product state)
    assert (es.post_ends_uncorrected_concurrence < 1e-12).all()


def test_operation_report_success_delivers_unentangled_pairs():
    ctrl, df, _ = run(pol("operation", report_success=True), [(A, B)] * 8)
    assert (df.outcome == "SUCCESS").all()          # the network believes it succeeded ...
    assert (df.del_concurrence < 1e-12).all()        # ... but no pair is entangled
    assert (df.del_F_phi_plus <= 0.5 + 1e-12).all()


# ---------------------------------------------------------------------------------------------
# QBHA-control
# ---------------------------------------------------------------------------------------------
def test_control_drop_times_out_and_holds_memories():
    ctrl, df, tr = run(pol("control", control_mode="drop"), [(A, B)] * 4, swap_failure_budget=None, trace=True)
    assert (df.outcome == "TIMEOUT").all() and (df.delivered == 0).all()
    assert (df.esb_accept + df.esb_reject == 0).all()   # the ends never heard back
    es = tr.dataframe().query("event == 'ES_A'")
    assert es.bsm_executed.all() and es.is_success.all()  # a correct BSM was done, then silenced


def test_control_flip_delivers_wrong_pauli_frame():
    _, df, _ = run(pol("control", control_mode="flip"), [(A, B)] * 12)
    assert (df.outcome == "SUCCESS").all()
    assert np.allclose(df.del_F_phi_plus, 0, atol=1e-9)          # wrong frame w.r.t. Phi+ ...
    assert np.allclose(df.del_F_best, 1, atol=1e-9)              # ... but still a perfect Bell state
    assert np.allclose(df.del_concurrence, 1, atol=1e-9)


def test_control_delay_increases_latency_or_expires():
    delay = 300 * 10**6   # 300 us
    _, d0, _ = run({}, [(A, B)] * 4)
    _, d1, _ = run(pol("control", control_mode="delay", control_delay_ps=delay), [(A, B)] * 4)
    assert (d1.outcome == "SUCCESS").all()
    assert (d1.latency_ps.values - d0.latency_ps.values >= delay).all()
    # with a memory cutoff shorter than the delay the delayed results are rejected
    hw = HardwareProfile(memory_cutoff_s=150e-6)
    _, d2, _ = run(pol("control", control_mode="delay", control_delay_ps=delay), [(A, B)] * 4, hw,
                   swap_failure_budget=None)
    assert (d2.delivered == 0).all()


# ---------------------------------------------------------------------------------------------
# Selection helpers (original model: floor(0.2 n) attackers, one honest target each)
# ---------------------------------------------------------------------------------------------
def test_attacker_and_target_selection():
    g = nx.barabasi_albert_graph(50, 2, seed=1)
    rng = np.random.default_rng(0)
    att = select_attackers(g, 0.2, rng)
    assert len(att) == 10 and len(set(att)) == 10
    tg = select_targets(g, att, rng)
    assert set(tg) == set(att) and all(t not in att for t in tg.values())
    top = select_attackers(g, 0.2, rng, placement="degree")
    deg = dict(g.degree())
    assert min(deg[v] for v in top) >= sorted(deg.values(), reverse=True)[9]
