"""GATE 3 — physical extensions and sanity checks.

* Pauli-channel memory decoherence on density matrices vs SeQUeNCe's own BDS decoherence model;
* BSM gate/measurement noise vs SeQUeNCe's analytical BDS swapping formula and the NumPy oracle;
* calibrated fast Barrett-Kok vs SeQUeNCe's photonic Barrett-Kok;
* monotonicity / causality / conservation sanity checks.
"""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
import pytest
from scipy.stats import ks_2samp
from sequence.components.memory import Memory
from sequence.kernel.event import Event
from sequence.kernel.process import Process
from sequence.kernel.timeline import Timeline

from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.noise import (apply_pauli_channel, apply_two_qubit_depolarizing, pauli_idle_probs)
from qra.physical.params import HardwareProfile
from qra.quantum import oracle
from qra.quantum.bell import (BELL_ORDER, bell_dm, bell_fidelities, pauli_channel, werner)
from qra.quantum.fast_generation import bk_attempt_probs
from qra.quantum.probe import joint_density

# SeQUeNCe BDS ordering of diagonal elements: [Phi+, Phi-, Psi+, Psi-] (I, Z, X, Y errors), see
# the transfer matrix in sequence.components.memory.Memory.bds_decohere
BDS_ORDER = ("phi+", "phi-", "psi+", "psi-")


def bds_of(rho):
    f = bell_fidelities(rho)
    return np.array([f[n] for n in BDS_ORDER])


# ---------------------------------------------------------------------------------------------
# Decoherence channel
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("errors", [(1 / 3, 1 / 3, 1 / 3), (0, 0, 1), (0.1, 0.2, 0.7)])
def test_idle_probabilities_valid_and_monotone(errors):
    prev_id = 1.0
    for t in np.linspace(0, 5, 26):
        p = pauli_idle_probs(t, 1.0, errors)
        assert all(-1e-12 <= v <= 1 + 1e-12 for v in p.values())
        assert sum(p.values()) == pytest.approx(1.0)
        assert p["I"] <= prev_id + 1e-12
        prev_id = p["I"]
    assert pauli_idle_probs(0.0, 1.0, errors)["I"] == 1.0
    assert pauli_idle_probs(1.0, -1, errors)["I"] == 1.0


class _Caller:
    def __init__(self, fn):
        self.fn = fn

    def go(self):
        self.fn()


@pytest.mark.parametrize("errors", [(1 / 3, 1 / 3, 1 / 3), (0, 0, 1), (0.2, 0.3, 0.5)])
@pytest.mark.parametrize("t_s", [0.05, 0.3, 1.0])
def test_density_decoherence_matches_sequence_bds(errors, t_s):
    """Our density-matrix channel reproduces SeQUeNCe's Memory.bds_decohere on a Bell pair."""
    T = 0.5
    f0 = 0.95
    # SeQUeNCe BDS reference
    tl_b = Timeline(formalism="bell_diagonal")
    m1 = Memory("m1", tl_b, f0, 1e6, 1, T, 1550, decoherence_errors=list(errors))
    m2 = Memory("m2", tl_b, f0, 1e6, 1, T, 1550, decoherence_errors=list(errors))
    tl_b.quantum_manager.set([m1.qstate_key, m2.qstate_key], [f0, (1 - f0) / 3, (1 - f0) / 3, (1 - f0) / 3])
    m1.last_update_time = m2.last_update_time = 1

    def deco():
        m1.bds_decohere()
        m2.bds_decohere()
    tl_b.schedule(Event(1 + int(t_s * 1e12), Process(_Caller(deco), "go", [])))
    tl_b.init()
    tl_b.run()
    ref = np.array(tl_b.quantum_manager.get(m1.qstate_key).state, dtype=float)
    # qra density-matrix channel
    tl_d = Timeline(formalism="density_matrix")
    a, b = tl_d.quantum_manager.new(), tl_d.quantum_manager.new()
    tl_d.quantum_manager.set([a, b], werner(f0))
    p = pauli_idle_probs(t_s, T, errors)
    apply_pauli_channel(tl_d.quantum_manager, a, p)
    apply_pauli_channel(tl_d.quantum_manager, b, p)
    ours = bds_of(joint_density(tl_d.quantum_manager, [a, b]))
    assert np.allclose(ours, ref, atol=1e-12)


def test_shorter_coherence_never_improves_fidelity():
    rho0 = bell_dm("phi+")
    prev = 1.0
    for T in (10, 1, 0.3, 0.1, 0.03):
        p = pauli_idle_probs(0.05, T)
        rho = pauli_channel(pauli_channel(np.kron(np.eye(1), rho0), p, 0, 2), p, 1, 2)
        f = bell_fidelities(rho)["phi+"]
        assert f <= prev + 1e-12
        prev = f


# ---------------------------------------------------------------------------------------------
# BSM noise
# ---------------------------------------------------------------------------------------------
def sequence_bds_swap(left, right, gate_fid, meas_fid):
    """Verbatim re-statement of EntanglementSwappingA_BDS.swapping_res (is_twirled=False)."""
    l1, l2, l3, l4 = left
    r1, r2, r3, r4 = right
    c_I = l1 * r1 + l2 * r2 + l3 * r3 + l4 * r4
    c_X = l1 * r2 + l2 * r1 + l3 * r4 + l4 * r3
    c_Y = l1 * r4 + l4 * r1 + l2 * r3 + l3 * r2
    c_Z = l1 * r3 + l3 * r1 + l2 * r4 + l4 * r2
    g, m = gate_fid, meas_fid
    return np.array([
        g * (m**2 * c_I + m * (1 - m) * (c_X + c_Z) + (1 - m) ** 2 * c_Y) + (1 - g) / 4,
        g * (m**2 * c_X + m * (1 - m) * (c_I + c_Y) + (1 - m) ** 2 * c_Z) + (1 - g) / 4,
        g * (m**2 * c_Z + m * (1 - m) * (c_I + c_Y) + (1 - m) ** 2 * c_X) + (1 - g) / 4,
        g * (m**2 * c_Y + m * (1 - m) * (c_X + c_Z) + (1 - m) ** 2 * c_I) + (1 - g) / 4])


@pytest.mark.parametrize("gate_fid,meas_fid", [(1, 1), (0.98, 1), (1, 0.95), (0.98, 0.95), (0.9, 0.9)])
@pytest.mark.parametrize("f1,f2", [(1, 1), (0.92, 0.92), (0.95, 0.8)])
def test_circuit_noise_model_matches_sequence_bds_formula(gate_fid, meas_fid, f1, f2):
    avg = oracle.noisy_swap_average(werner(f1), werner(f2), gate_fid, meas_fid)
    ref = sequence_bds_swap(bds_of(werner(f1)), bds_of(werner(f2)), gate_fid, meas_fid)
    assert np.allclose(bds_of(avg), ref, atol=1e-12)


def test_two_qubit_depolarizing_on_separate_factors():
    tl = Timeline(formalism="density_matrix")
    qm = tl.quantum_manager
    k = [qm.new() for _ in range(4)]
    qm.set([k[0], k[1]], bell_dm("phi+"))
    qm.set([k[2], k[3]], bell_dm("phi+"))
    apply_two_qubit_depolarizing(qm, [k[1], k[2]], 1.0)
    # fully depolarizing the two middle qubits destroys both pairs' correlations with the ends
    rho01 = joint_density(qm, [k[0], k[1]])
    assert np.allclose(rho01, np.eye(4) / 4)
    assert abs(np.trace(joint_density(qm, k)) - 1) < 1e-12


# ---------------------------------------------------------------------------------------------
# Fast vs photonic Barrett-Kok
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("eta", [0.0, 0.1, 0.5, 0.9, 1.0])
def test_bk_attempt_probabilities(eta):
    ps, pr2, pr1 = bk_attempt_probs(eta)
    assert all(0 <= p <= 1 for p in (ps, pr2, pr1)) and ps + pr2 + pr1 == pytest.approx(1)


@pytest.mark.parametrize("pair", [(0, 1), (1, 0)])
def test_fast_bk_matches_photonic_bk(pair):
    lat = {}
    att = {}
    for gm, seed in (("photonic", 8), ("fast", 9)):
        hw = HardwareProfile(link_length_km=1.0, memory_efficiency=0.6, raw_fidelity=0.9, generation_model=gm)
        ctrl, _ = run_sequence(RunSpec(nx.path_graph(2), hw, [pair] * 300, seed=seed, swap_failure_budget=None,
                                       window_ps=10**10, slot_ps=10**10))
        df = pd.DataFrame(ctrl.results())
        assert (df.outcome == "SUCCESS").all()
        assert np.allclose(df.del_F_phi_plus, 0.9)
        lat[gm] = df.latency_ps.values
        att[gm] = df.eg_fail.mean()
    # photonic BK aligns emissions to the 12.5 ns quantum-channel time bins (80 MHz) and adds 10 ps
    # scheduling gaps; the fast model ignores this sub-0.1 % granularity
    assert abs(int(lat["photonic"].min()) - int(lat["fast"].min())) <= 100_000
    # compare at 1 us resolution (>> 12.5 ns bin offset, << 20 us attempt spacing)
    us = {k: np.round(v / 1e6) for k, v in lat.items()}
    assert ks_2samp(us["photonic"], us["fast"]).pvalue > 0.01
    expected_fail = 1 / bk_attempt_probs(0.6)[0] - 1
    for v in att.values():
        assert abs(v - expected_fail) < 4 * np.sqrt(1 - 0.18) / 0.18 / np.sqrt(300)


# ---------------------------------------------------------------------------------------------
# Sanity
# ---------------------------------------------------------------------------------------------
def test_transmissivity_decreases_with_distance():
    etas = [HardwareProfile(link_length_km=L, attenuation_db_per_km=0.2).eta_half_link for L in (0, 1, 5, 10, 50)]
    assert all(a > b for a, b in zip(etas, etas[1:]))
    assert etas[0] == 1.0
    assert HardwareProfile(link_length_km=10, attenuation_db_per_km=0.2).eta_half_link == pytest.approx(10 ** (-0.1))


def _chain(hw, seed=3, n=6, links=3):
    return run_sequence(RunSpec(nx.path_graph(links + 1), hw, [(0, links)] * n, seed=seed,
                                swap_failure_budget=None, window_ps=10**11, slot_ps=10**11))[0]


def test_decoherence_changes_only_fidelity_not_event_history():
    base = HardwareProfile(link_length_km=2, memory_efficiency=0.5, raw_fidelity=0.95, generation_model="fast")
    a = pd.DataFrame(_chain(base).results())
    b = pd.DataFrame(_chain(base.with_(t_coherence_s=0.01)).results())
    assert (a.latency_ps.values == b.latency_ps.values).all()
    assert (a.eg_fail.values == b.eg_fail.values).all()
    assert (b.del_F_phi_plus < a.del_F_phi_plus - 1e-6).all()


def test_fidelity_monotone_in_coherence_time_and_distance():
    base = HardwareProfile(link_length_km=2, memory_efficiency=0.5, raw_fidelity=0.95, generation_model="fast",
                           t_coherence_s=0.05)
    f_T = [pd.DataFrame(_chain(base.with_(t_coherence_s=T)).results()).del_F_phi_plus.mean() for T in (1.0, 0.1, 0.01)]
    assert f_T[0] > f_T[1] > f_T[2]
    # longer links, same seed: generation slower (more loss + longer delays) -> lower fidelity on average
    f_L = [pd.DataFrame(_chain(base.with_(link_length_km=L, attenuation_db_per_km=0.2), n=20).results()).del_F_phi_plus.mean()
           for L in (1, 10, 40)]
    assert f_L[0] > f_L[1] > f_L[2]


def test_memories_released_and_states_normalized_after_run():
    hw = HardwareProfile(link_length_km=2, memory_efficiency=0.5, raw_fidelity=0.95, generation_model="fast",
                         t_coherence_s=0.1, gate_fidelity=0.98, meas_fidelity=0.95)
    g = nx.convert_node_labels_to_integers(nx.grid_2d_graph(3, 3))
    rng = np.random.default_rng(1)
    pairs = [tuple(int(x) for x in rng.choice(9, 2, replace=False)) for _ in range(15)]
    ctrl, _ = run_sequence(RunSpec(g, hw, pairs, seed=2, window_ps=10**11, slot_ps=10**11))
    for router in ctrl.routers.values():
        for info in router.resource_manager.memory_manager:
            assert info.state == "RAW"
    qm = ctrl.tl.quantum_manager
    for key in list(qm.states.keys())[:50]:
        st = qm.get(key)
        assert abs(np.trace(np.asarray(st.state)) - 1) < 1e-9
    for st in ctrl.results():
        assert st["outcome"] in ("SUCCESS", "FAIL_SWAP", "TIMEOUT", "REJECTED", "NO_ROUTE")
        if st["outcome"] == "SUCCESS":
            assert 0 <= st["del_F_phi_plus"] <= 1 and st["latency_ps"] > 0
