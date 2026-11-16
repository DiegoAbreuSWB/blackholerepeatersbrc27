"""GATE 1 — entanglement swapping A—R—B is physically executed by SeQUeNCe.

Three groups:
1. independent four-qubit oracle (NumPy only);
2. SeQUeNCe's *unmodified* circuit swapping protocols driven on pre-set pairs, compared state by
   state with the oracle, plus negative controls;
3. full SeQUeNCe stack (RSVP, rules, Barrett-Kok generation, swapping, corrections) on A—R—B.
"""
from __future__ import annotations

import networkx as nx
import numpy as np
import pytest
from scipy.stats import chisquare
from sequence.entanglement_management.swapping.swapping_circuit import EntanglementSwappingB_Circuit

from qra.experiments.harness import build_arb, install_swap, prepare_pairs
from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import HardwareProfile
from qra.quantum import oracle
from qra.quantum.bell import (bell_dm, bell_fidelities, best_bell, concurrence, is_valid_density,
                              negativity, werner)
from qra.quantum.probe import pair_density
from qra.quantum.protocols import QraSwappingA, QraSwappingB
from qra.quantum.trace import Tracer

UNCORRECTED = {"00": "phi+", "01": "psi+", "10": "phi-", "11": "psi-"}  # oracle, CNOT(R1->R2), H(R1)


def random_density(rng, rank=4):
    G = rng.normal(size=(4, rank)) + 1j * rng.normal(size=(4, rank))
    rho = G @ G.conj().T
    return rho / np.trace(rho)


def run_controlled(seed, rho_ar=None, rho_rb=None, success_prob=1.0, esa_cls=None, esb_cls=None, **kw):
    arb = build_arb(seed, **kw)
    prepare_pairs(arb, rho_ar, rho_rb)
    install_swap(arb, success_prob=success_prob, esa_cls=esa_cls, esb_cls=esb_cls)
    with Tracer() as tr:
        if esa_cls is not None:
            tr.patch_class(esa_cls)
        if esb_cls is not None:
            tr.patch_class(esb_cls)
        arb.tl.run()
    return arb, tr


# ---------------------------------------------------------------------------------------------
# 1. Oracle
# ---------------------------------------------------------------------------------------------
def test_oracle_ab_is_product_before_swap():
    rho_ab = oracle.ab_before_swap(oracle.initial_state())
    assert np.allclose(rho_ab, np.eye(4) / 4)
    assert concurrence(rho_ab) < 1e-12 and negativity(rho_ab) < 1e-12


def test_oracle_bell_projection():
    for br in oracle.bell_projection(oracle.initial_state()):
        assert br.probability == pytest.approx(0.25)
        name, f = best_bell(br.rho_ab)
        assert name == br.label and f == pytest.approx(1.0)


def test_oracle_circuit_corrections_restore_phi_plus():
    for br in oracle.circuit_bsm(oracle.initial_state()):
        assert br.probability == pytest.approx(0.25)
        assert bell_fidelities(br.rho_ab)["phi+"] == pytest.approx(1.0)


def test_oracle_uncorrected_states_are_other_bell_states():
    for br in oracle.circuit_bsm(oracle.initial_state(), apply_correction=False):
        assert best_bell(br.rho_ab)[0] == UNCORRECTED[br.label]
        assert concurrence(br.rho_ab) == pytest.approx(1.0)


def test_oracle_werner_closed_form():
    for f1, f2 in [(1, 1), (0.9, 0.8), (0.75, 0.6), (0.5, 0.5)]:
        avg = oracle.averaged_output(oracle.circuit_bsm(oracle.initial_state(werner(f1), werner(f2))))
        assert bell_fidelities(avg)["phi+"] == pytest.approx(oracle.werner_swap_fidelity(f1, f2))


# ---------------------------------------------------------------------------------------------
# 2. SeQUeNCe protocol on pre-set pairs vs oracle
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("seed", range(24))
def test_sequence_swap_matches_oracle(seed):
    arb, tr = run_controlled(seed)
    es = tr.events("ES_A")[0]
    bs = {r["node"]: r for r in tr.events("ES_B")}
    # no remote entanglement before the swap
    assert es["pre_ends_concurrence"] < 1e-12
    assert es["pre_left_F_phi_plus"] == pytest.approx(1) and es["pre_right_F_phi_plus"] == pytest.approx(1)
    # an explicit BSM was executed and the uncorrected state is the oracle's Bell state
    assert es["bsm_executed"] and es["is_success"]
    assert es["post_ends_uncorrected_best_bell"] == UNCORRECTED[es["meas_res"]]
    assert es["post_ends_uncorrected_concurrence"] == pytest.approx(1)
    # outcome is forwarded only to B, which applies Z^m0 X^m1
    assert bs["B"]["msg_meas_res"] == es["meas_res"] and bs["A"]["msg_meas_res"] == ""
    rho = pair_density(arb.tl, arb.mem_A, arb.mem_B)
    assert is_valid_density(rho)
    assert bell_fidelities(rho)["phi+"] == pytest.approx(1.0)
    # intermediate memories consumed, end memories re-labelled to each other
    assert es["left_memo_reset"] and es["right_memo_reset"]
    assert arb.mem_A.entangled_memory == {"node_id": "B", "memo_id": arb.mem_B.name}
    assert arb.mem_B.entangled_memory == {"node_id": "A", "memo_id": arb.mem_A.name}
    # causality: classical results arrive after the swap by exactly the channel delays
    assert bs["A"]["t_ps"] == arb.t_swap + arb.cc_delay["AR"]
    assert bs["B"]["t_ps"] == arb.t_swap + arb.cc_delay["RB"]


def test_sequence_outcome_frequencies_are_uniform():
    counts = {k: 0 for k in UNCORRECTED}
    for seed in range(400):
        _, tr = run_controlled(seed)
        counts[tr.events("ES_A")[0]["meas_res"]] += 1
    stat, p = chisquare(list(counts.values()))
    assert p > 1e-3, counts


@pytest.mark.parametrize("seed", range(12))
def test_sequence_arbitrary_mixed_inputs_match_oracle(seed):
    rng = np.random.default_rng(1000 + seed)
    rho_ar, rho_rb = random_density(rng), random_density(rng)
    arb, tr = run_controlled(seed, rho_ar, rho_rb)
    m = tr.events("ES_A")[0]["meas_res"]
    branches = {b.label: b for b in oracle.circuit_bsm(oracle.initial_state(rho_ar, rho_rb))}
    rho_seq = pair_density(arb.tl, arb.mem_A, arb.mem_B)
    assert np.allclose(rho_seq, branches[m].rho_ab, atol=1e-9)


@pytest.mark.parametrize("f1,f2", [(0.95, 0.9), (0.8, 0.7)])
def test_sequence_werner_inputs(f1, f2):
    for seed in range(8):
        arb, _ = run_controlled(seed, werner(f1), werner(f2))
        f = bell_fidelities(pair_density(arb.tl, arb.mem_A, arb.mem_B))["phi+"]
        assert f == pytest.approx(oracle.werner_swap_fidelity(f1, f2), abs=1e-9)


def test_no_direct_link_between_A_and_B():
    arb = build_arb(0)
    assert "B" not in arb.A.cchannels and "B" not in arb.A.qchannels
    assert "A" not in arb.B.cchannels and "A" not in arb.B.qchannels


# ---------------------------------------------------------------------------------------------
# 2b. Negative controls
# ---------------------------------------------------------------------------------------------
def test_missing_pair_is_refused():
    """Without the R—B pair SeQUeNCe refuses to pair the swapping protocol with B at all."""
    arb = build_arb(0)
    prepare_pairs(arb, make_rb=False)
    with pytest.raises(Exception, match="Cannot pair protocol"):
        install_swap(arb)
    assert concurrence(pair_density(arb.tl, arb.mem_A, arb.mem_B)) < 1e-12
    # and if the memory is labelled but holds no state (fidelity 0), start() asserts
    arb = build_arb(0)
    prepare_pairs(arb)
    arb.mem_R2.fidelity = 0
    install_swap(arb)
    with pytest.raises(AssertionError):
        arb.tl.run()


@pytest.mark.parametrize("seed", range(6))
def test_swapping_disabled_gives_no_remote_pair(seed):
    arb, tr = run_controlled(seed, success_prob=0.0)
    es = tr.events("ES_A")[0]
    assert not es["is_success"] and not es["bsm_executed"]
    assert all(not r["accepted"] for r in tr.events("ES_B"))
    assert arb.mem_A.entangled_memory["node_id"] is None and arb.mem_B.entangled_memory["node_id"] is None
    assert concurrence(pair_density(arb.tl, arb.mem_A, arb.mem_B)) < 1e-12


class NoCorrectionB(EntanglementSwappingB_Circuit):
    """Faulty end node: accepts the swap but never applies the Pauli correction."""
    x_cir = z_cir = x_z_cir = None

    def received_message(self, src, msg):
        if msg.fidelity > 0 and self.owner.timeline.now() < msg.expire_time:
            msg.meas_res = [0, 0]
        super().received_message(src, msg)


def test_wrong_correction_is_detected_as_wrong_frame_not_as_no_entanglement():
    seen = {}
    for seed in range(40):
        arb, tr = run_controlled(seed, esb_cls=NoCorrectionB)
        m = tr.events("ES_A")[0]["meas_res"]
        rho = pair_density(arb.tl, arb.mem_A, arb.mem_B)
        name, fbest = best_bell(rho)
        assert name == UNCORRECTED[m] and fbest == pytest.approx(1)
        assert concurrence(rho) == pytest.approx(1)
        seen[m] = bell_fidelities(rho)["phi+"]
    assert set(seen) == set(UNCORRECTED)
    assert seen["00"] == pytest.approx(1) and all(seen[k] == pytest.approx(0) for k in ("01", "10", "11"))


def test_update_expire_time_quirk_documented():
    """SeQUeNCe 1.3.1: update_expire_time() on a memory without an expiration event schedules an
    expiry but does not record it, so get_expire_time() keeps returning inf."""
    arb = build_arb(0)
    arb.mem_R1.update_expire_time(5 * 10**6)
    assert arb.mem_R1.get_expire_time() == float("inf")


def test_expired_memory_rejects_swap_result():
    arb = build_arb(0)
    prepare_pairs(arb)
    install_swap(arb)
    # R's memories expire at t = 2 us (swap at 1 us); results need 5 us / 7 us to arrive
    for m in (arb.mem_R1, arb.mem_R2):
        m.coherence_time = 2e-6
        m._schedule_expiration()
    with Tracer() as tr:
        arb.tl.run()
    assert tr.events("ES_A")[0]["is_success"]
    assert all(not r["accepted"] for r in tr.events("ES_B"))
    assert arb.mem_A.entangled_memory["node_id"] is None and arb.mem_B.entangled_memory["node_id"] is None


def test_lost_classical_result_leaves_inconsistent_half_claim():
    """If B never receives the result, A claims a pair that B does not: success must require both."""
    from sequence.kernel.event import Event
    from sequence.kernel.process import Process
    arb = build_arb(3)
    prepare_pairs(arb)
    install_swap(arb)
    arb.tl.schedule(Event(arb.t_swap + 1, Process(arb.B, "set_down", [True])))
    with Tracer() as tr:
        arb.tl.run()
    assert [r["node"] for r in tr.events("ES_B")] == ["A"]
    assert arb.mem_A.entangled_memory["node_id"] == "B"
    assert arb.mem_B.entangled_memory["node_id"] == "R"   # stale: B still believes it is paired with R


# ---------------------------------------------------------------------------------------------
# 2c. qra subclasses are behaviourally identical to SeQUeNCe's classes when no hook is active
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("seed", range(10))
def test_qra_classes_equivalent_to_sequence(seed):
    rng = np.random.default_rng(seed)
    rho_ar, rho_rb = random_density(rng), random_density(rng)
    a1, t1 = run_controlled(seed, rho_ar, rho_rb, success_prob=0.7)
    a2, t2 = run_controlled(seed, rho_ar, rho_rb, success_prob=0.7, esa_cls=QraSwappingA, esb_cls=QraSwappingB)
    e1, e2 = t1.events("ES_A")[0], t2.events("ES_A")[0]
    assert (e1["is_success"], e1["meas_res"]) == (e2["is_success"], e2["meas_res"])
    assert np.allclose(pair_density(a1.tl, a1.mem_A, a1.mem_B), pair_density(a2.tl, a2.mem_A, a2.mem_B))


# ---------------------------------------------------------------------------------------------
# 3. Full SeQUeNCe stack on A—R—B
# ---------------------------------------------------------------------------------------------
def test_full_stack_ARB_ideal():
    g = nx.path_graph(3)
    ctrl, tr = run_sequence(RunSpec(g, HardwareProfile(), [(0, 2)] * 6 + [(2, 0)] * 6, seed=7,
                                    swap_failure_budget=None), trace=True)
    df = tr.dataframe()
    topo_names = {e.name for e in ctrl.topo.tl.entities.values()}
    assert "BSM.n0.n2" not in topo_names and "BSM.n0.n1" in topo_names
    for st in ctrl.results():
        assert st["outcome"] == "SUCCESS" and st["path"] in ("0-1-2", "2-1-0")
        assert st["del_F_phi_plus"] == pytest.approx(1.0) and st["del_concurrence"] == pytest.approx(1.0)
        ev = df[df.request_id == st["rid"]]
        es = ev[ev.event == "ES_A"]
        assert len(es) == 1
        t_es = es.t_ps.iloc[0]
        eg = ev[ev.event == "EG_SUCCESS"]
        assert (eg.t_ps <= t_es).all() and len(eg) == 4    # two links, both ends each
        assert es.pre_ends_concurrence.iloc[0] < 1e-12       # no A—B entanglement before swap
        esb = ev[ev.event == "ES_B"]
        assert (esb.t_ps == t_es + 5 * 10**6).all()          # 1 km at 2e8 m/s
        assert st["t_done"] == esb.t_ps.max()                 # delivery only after both ends updated


def test_full_stack_swap_disabled_never_delivers():
    g = nx.path_graph(3)
    ctrl, _ = run_sequence(RunSpec(g, HardwareProfile(swap_success_prob=0.0), [(0, 2)] * 5, seed=3))
    for st in ctrl.results():
        assert st["outcome"] == "FAIL_SWAP" and st["delivered"] == 0 and st["n_fail_natural"] == 2


def test_full_stack_destination_down_times_out():
    from sequence.kernel.event import Event
    from sequence.kernel.process import Process
    g = nx.path_graph(3)
    spec = RunSpec(g, HardwareProfile(), [(0, 2)], seed=3)
    import qra.experiments.sequence_net as sn
    orig = sn.RequestController.on_reservation

    def down_after_approval(self, reservation, result):
        orig(self, reservation, result)
        self.tl.schedule(Event(self.tl.now() + 1, Process(self.routers["n2"], "set_down", [True])))
    sn.RequestController.on_reservation = down_after_approval
    try:
        ctrl, _ = run_sequence(spec)
    finally:
        sn.RequestController.on_reservation = orig
    st = ctrl.results()[0]
    assert st["approved"] and st["outcome"] == "TIMEOUT" and st["delivered"] == 0
