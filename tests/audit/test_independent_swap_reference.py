"""Audit A3 — SeQUeNCe circuit swapping against a reference written from scratch for the audit.

Independence from the code under audit: nothing is imported from ``qra`` (no oracle, no bell helpers,
no harness, no probe, no tracer). The reference uses Bell-state projectors (not the BSM circuit) and
derives the Pauli-frame correction from the requirement "ideal inputs must end in Phi+", instead of
copying SeQUeNCe's convention. SeQUeNCe is driven through its own protocol factories.

Checks, for A—R—B and A—R1—R2—B with arbitrary mixed input states:
  * the A–B reduced state is a product state before any swap (no end-to-end entanglement);
  * after the swap(s), the end-to-end density matrix equals the reference post-measurement state for
    the heralded Bell outcome(s), corrected; the outcome→Bell-state map is a fixed bijection;
  * outcome frequencies follow the reference Born probabilities (chi-square);
  * intermediate memories are released; classical results arrive after the channel delay.
"""
from __future__ import annotations

import itertools

import numpy as np
import pytest
from scipy.stats import chisquare
from sequence.components.optical_channel import ClassicalChannel
from sequence.constants import DENSITY_MATRIX_FORMALISM
from sequence.entanglement_management.swapping.swapping_base import EntanglementSwappingA, EntanglementSwappingB
from sequence.entanglement_management.swapping.swapping_circuit import EntanglementSwappingB_Circuit
from sequence.kernel.event import Event
from sequence.kernel.process import Process
from sequence.kernel.timeline import Timeline
from sequence.topology.node import QuantumRouter

# ------------------------------------------------------------------ reference (from scratch) ------
s = 1 / np.sqrt(2)
I2 = np.eye(2, dtype=complex)
PX = np.array([[0, 1], [1, 0]], dtype=complex)
PZ = np.array([[1, 0], [0, -1]], dtype=complex)
BELL = {"PHI+": np.array([s, 0, 0, s], complex), "PHI-": np.array([s, 0, 0, -s], complex),
        "PSI+": np.array([0, s, s, 0], complex), "PSI-": np.array([0, s, -s, 0], complex)}
PAULIS = {"I": I2, "X": PX, "Z": PZ, "ZX": PZ @ PX}


def kron(*ms):
    out = np.array([[1.0 + 0j]])
    for m in ms:
        out = np.kron(out, m)
    return out


def ptrace(rho, keep, n):
    """Partial trace keeping the qubits in `keep` (in that order); qubit 0 is the most significant."""
    t = rho.reshape([2] * (2 * n))
    drop = [q for q in range(n) if q not in keep]
    for k, q in enumerate(sorted(drop, reverse=True)):
        m = n - k
        t = np.trace(t, axis1=q, axis2=q + m)
    order = sorted(keep)
    d = len(keep)
    t = t.reshape(2 ** d, 2 ** d)
    perm = [order.index(q) for q in keep]
    t = t.reshape([2] * (2 * d)).transpose(perm + [p + d for p in perm]).reshape(2 ** d, 2 ** d)
    return t


def bell_measure(rho4, beta):
    """Project qubits 1,2 of a 4-qubit state on Bell state `beta`; return (prob, normalized rho of qubits 0,3)."""
    P = kron(I2, np.outer(BELL[beta], BELL[beta].conj()), I2)
    post = P @ rho4 @ P
    p = float(np.real(np.trace(post)))
    return p, (ptrace(post, [0, 3], 4) / p if p > 1e-15 else None)


def derive_corrections():
    """For each Bell outcome, the Pauli on the right end that maps the ideal heralded state back to Phi+."""
    phi = np.outer(BELL["PHI+"], BELL["PHI+"].conj())
    rho4 = kron(phi, phi)
    corr = {}
    for beta in BELL:
        _, out = bell_measure(rho4, beta)
        hits = [k for k, U in PAULIS.items()
                if np.isclose(np.real(BELL["PHI+"].conj() @ kron(I2, U) @ out @ kron(I2, U).conj().T @ BELL["PHI+"]), 1)]
        assert len(hits) == 1
        corr[beta] = PAULIS[hits[0]]
    return corr


CORR = derive_corrections()


def reference_swap(rho_l, rho_r, beta):
    p, out = bell_measure(kron(rho_l, rho_r), beta)
    U = kron(I2, CORR[beta])
    return p, U @ out @ U.conj().T


def concurrence(rho):
    yy = np.kron([[0, -1j], [1j, 0]], [[0, -1j], [1j, 0]])
    ev = np.sqrt(np.abs(np.sort(np.real(np.linalg.eigvals(rho @ yy @ rho.conj() @ yy)))[::-1]))
    return max(0.0, ev[0] - ev[1] - ev[2] - ev[3])


def random_density(rng, rank=4):
    G = rng.normal(size=(4, rank)) + 1j * rng.normal(size=(4, rank))
    rho = G @ G.conj().T
    return rho / np.trace(rho)


# ------------------------------------------------------------------ SeQUeNCe driver ---------------
HOP_PS = 5 * 10**6


def build_chain(names, memo_sizes, seed):
    tl = Timeline(formalism=DENSITY_MATRIX_FORMALISM)
    nodes = {n: QuantumRouter(n, tl, memo_size=m) for n, m in zip(names, memo_sizes)}
    for i, nd in enumerate(nodes.values()):
        nd.set_seed(seed * 10 + i)
    for (i, a), (j, b) in itertools.permutations(enumerate(names), 2):
        ch = ClassicalChannel(f"cc-{a}-{b}", tl, distance=1, delay=abs(i - j) * HOP_PS)
        ch.set_ends(nodes[a], b)
    tl.init()
    mem = {n: nd.get_components_by_type("MemoryArray")[0] for n, nd in nodes.items()}
    return tl, nodes, mem


def entangle(tl, nx_, mx, ny, my, rho):
    tl.quantum_manager.set([mx.qstate_key, my.qstate_key], np.asarray(rho, complex))
    for nd, m, ond, om in ((nx_, mx, ny, my), (ny, my, nx_, mx)):
        m.entangled_memory = {"node_id": ond.name, "memo_id": om.name}
        m.fidelity = 0.9
        nd.resource_manager.memory_manager.get_info_by_memory(m).to_entangled()


def schedule_swap(tl, nodes, mid, m_left, m_right, t_ps, tag):
    L, R = m_left.entangled_memory["node_id"], m_right.entangled_memory["node_id"]
    xL = next(m for m in nodes[L].get_components_by_type("MemoryArray")[0].memories
              if m.name == m_left.entangled_memory["memo_id"])
    xR = next(m for m in nodes[R].get_components_by_type("MemoryArray")[0].memories
              if m.name == m_right.entangled_memory["memo_id"])
    esa = EntanglementSwappingA.create(nodes[mid], f"ESA.{tag}", m_left, m_right, 1.0)
    esb_l = EntanglementSwappingB.create(nodes[L], f"ESB.{tag}.{L}", xL)
    esb_r = EntanglementSwappingB.create(nodes[R], f"ESB.{tag}.{R}", xR)
    esa.set_others(esb_l.name, L, [xL.name])
    esa.set_others(esb_r.name, R, [xR.name])
    esb_l.set_others(esa.name, mid, [m_left.name])
    esb_r.set_others(esa.name, mid, [m_right.name])
    for node, proto, mems in ((nodes[mid], esa, (m_left, m_right)), (nodes[L], esb_l, (xL,)), (nodes[R], esb_r, (xR,))):
        node.protocols.append(proto)
        for m in mems:
            m.detach(m.memory_array)
            m.attach(proto)
    tl.schedule(Event(t_ps, Process(esa, "start", [])))
    return xL, xR


def joint(qm, keys):
    """Reduced density matrix of `keys` (in order), built only from SeQUeNCe's stored states."""
    states, seen = [], []
    for k in keys:
        st = qm.get(k)
        if st.keys[0] not in seen:
            seen.extend(st.keys)
            states.append(st)
    allkeys = [k for st in states for k in st.keys]
    rho = kron(*[np.asarray(st.state, complex) for st in states])
    return ptrace(rho, [allkeys.index(k) for k in keys], len(allkeys))


@pytest.fixture
def outcomes(monkeypatch):
    log = []
    orig = EntanglementSwappingB_Circuit.received_message

    def rec(self, src, msg):
        log.append((self.owner.name, src, tuple(msg.meas_res), self.owner.timeline.now()))
        return orig(self, src, msg)
    monkeypatch.setattr(EntanglementSwappingB_Circuit, "received_message", rec)
    return log


MAP_TEXTBOOK = {(0, 0): "PHI+", (0, 1): "PSI+", (1, 0): "PHI-", (1, 1): "PSI-"}


def infer_beta(rho_seq, rho_l, rho_r):
    """Which Bell outcome's reference state matches SeQUeNCe's final state (must be unique)."""
    hits = [b for b in BELL if (r := reference_swap(rho_l, rho_r, b))[0] > 1e-12
            and np.allclose(rho_seq, r[1], atol=1e-9)]
    return hits


# ------------------------------------------------------------------ tests --------------------------
def test_reference_self_consistency():
    phi = np.outer(BELL["PHI+"], BELL["PHI+"].conj())
    for beta in BELL:
        p, out = reference_swap(phi, phi, beta)
        assert p == pytest.approx(0.25)
        assert np.real(BELL["PHI+"].conj() @ out @ BELL["PHI+"]) == pytest.approx(1)
    # the textbook circuit CNOT(r1->r2), H(r1) maps Bell states to computational outcomes as MAP_TEXTBOOK
    H = np.array([[1, 1], [1, -1]], complex) * s
    CN = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], complex)
    U = kron(H, I2) @ CN
    for (m0, m1), beta in MAP_TEXTBOOK.items():
        v = U @ BELL[beta]
        assert abs(v[2 * m0 + m1]) == pytest.approx(1)


@pytest.mark.parametrize("seed", range(16))
def test_arb_mixed_inputs_match_independent_reference(seed, outcomes):
    rng = np.random.default_rng(7000 + seed)
    rho_ar, rho_rb = random_density(rng), random_density(rng)
    tl, nodes, mem = build_chain(["A", "R", "B"], [1, 2, 1], seed)
    entangle(tl, nodes["A"], mem["A"][0], nodes["R"], mem["R"][0], rho_ar)
    entangle(tl, nodes["R"], mem["R"][1], nodes["B"], mem["B"][0], rho_rb)
    ab0 = joint(tl.quantum_manager, [mem["A"][0].qstate_key, mem["B"][0].qstate_key])
    assert np.allclose(ab0, np.kron(ptrace(rho_ar, [0], 2), ptrace(rho_rb, [1], 2)), atol=1e-12)  # product
    schedule_swap(tl, nodes, "R", mem["R"][0], mem["R"][1], 10**6, "R")
    tl.run()
    rho = joint(tl.quantum_manager, [mem["A"][0].qstate_key, mem["B"][0].qstate_key])
    (m,) = {o[2] for o in outcomes if o[0] == "B"}
    hits = infer_beta(rho, rho_ar, rho_rb)
    assert hits == [MAP_TEXTBOOK[m]], (m, hits)
    assert concurrence(rho) == pytest.approx(concurrence(reference_swap(rho_ar, rho_rb, hits[0])[1]), abs=1e-9)
    # causality and resources
    t_b = [o[3] for o in outcomes if o[0] == "B"][0]
    assert t_b == 10**6 + HOP_PS
    assert mem["R"][0].entangled_memory["node_id"] is None and mem["R"][1].entangled_memory["node_id"] is None
    assert mem["A"][0].entangled_memory["node_id"] == "B" and mem["B"][0].entangled_memory["node_id"] == "A"


def test_arb_outcome_frequencies_follow_born_rule(outcomes):
    rng = np.random.default_rng(99)
    rho_ar, rho_rb = random_density(rng, rank=2), random_density(rng, rank=2)
    probs = {m: reference_swap(rho_ar, rho_rb, b)[0] for m, b in MAP_TEXTBOOK.items()}
    assert max(probs.values()) - min(probs.values()) > 0.05      # non-uniform: the test is discriminative
    counts = dict.fromkeys(MAP_TEXTBOOK, 0)
    N = 600
    for seed in range(N):
        outcomes.clear()
        tl, nodes, mem = build_chain(["A", "R", "B"], [1, 2, 1], 10_000 + seed)
        entangle(tl, nodes["A"], mem["A"][0], nodes["R"], mem["R"][0], rho_ar)
        entangle(tl, nodes["R"], mem["R"][1], nodes["B"], mem["B"][0], rho_rb)
        schedule_swap(tl, nodes, "R", mem["R"][0], mem["R"][1], 10**6, "R")
        tl.run()
        counts[[o[2] for o in outcomes if o[0] == "B"][0]] += 1
    f_obs = [counts[m] for m in MAP_TEXTBOOK]
    f_exp = [N * probs[m] for m in MAP_TEXTBOOK]
    assert chisquare(f_obs, f_exp).pvalue > 1e-3, (f_obs, f_exp)


@pytest.mark.parametrize("seed", range(10))
@pytest.mark.parametrize("order", ["R1_first", "R2_first"])
def test_chain_arrb_mixed_inputs_match_independent_reference(seed, order, outcomes):
    rng = np.random.default_rng(8000 + seed)
    r1, r2, r3 = random_density(rng), random_density(rng), random_density(rng)
    tl, nodes, mem = build_chain(["A", "R1", "R2", "B"], [1, 2, 2, 1], seed)
    entangle(tl, nodes["A"], mem["A"][0], nodes["R1"], mem["R1"][0], r1)
    entangle(tl, nodes["R1"], mem["R1"][1], nodes["R2"], mem["R2"][0], r2)
    entangle(tl, nodes["R2"], mem["R2"][1], nodes["B"], mem["B"][0], r3)
    kA, kB = mem["A"][0].qstate_key, mem["B"][0].qstate_key
    ab0 = joint(tl.quantum_manager, [kA, kB])
    assert concurrence(ab0) < 1e-12
    assert np.allclose(ab0, np.kron(ptrace(ab0, [0], 2), ptrace(ab0, [1], 2)), atol=1e-12)
    first, second = (("R1", "R2"), ("R2", "R1"))[order == "R2_first"]
    schedule_swap(tl, nodes, first, mem[first][0], mem[first][1], 10**6, first)
    tl.run()
    mid = joint(tl.quantum_manager, [kA, kB])
    assert concurrence(mid) < 1e-12                       # still no A–B entanglement after one swap
    t2 = tl.now() + 10**6
    schedule_swap(tl, nodes, second, mem[second][0], mem[second][1], t2, second)
    tl.run()
    rho = joint(tl.quantum_manager, [kA, kB])
    m_first = [o[2] for o in outcomes if o[1] == first and o[0] == ("R2" if first == "R1" else "B")]
    m_second = [o[2] for o in outcomes if o[1] == second and o[0] == "B"]
    assert len(m_first) == 1 and len(m_second) == 1
    b1, b2 = MAP_TEXTBOOK[m_first[0]], MAP_TEXTBOOK[m_second[0]]
    if first == "R1":
        _, rho_a_r2 = reference_swap(r1, r2, b1)
        _, ref = reference_swap(rho_a_r2, r3, b2)
    else:
        _, rho_r1_b = reference_swap(r2, r3, b1)
        _, ref = reference_swap(r1, rho_r1_b, b2)
    assert np.allclose(rho, ref, atol=1e-9)
    for n in ("R1", "R2"):
        assert all(m.entangled_memory["node_id"] is None for m in mem[n])
    assert mem["A"][0].entangled_memory["node_id"] == "B" and mem["B"][0].entangled_memory["node_id"] == "A"
    # the final correction cannot precede the classical message from the last swapping node
    t_last = [o[3] for o in outcomes if o[1] == second and o[0] == "B"][0]
    hops = 1 if second == "R2" else 2
    assert t_last == t2 + hops * HOP_PS


def test_mutation_sanity_wrong_correction_breaks_reference(outcomes, monkeypatch):
    """Adversarial control: with SeQUeNCe's X/Z corrections swapped, the reference must disagree."""
    monkeypatch.setattr(EntanglementSwappingB_Circuit, "x_cir", EntanglementSwappingB_Circuit.z_cir)
    disagreements = 0
    for seed in range(12):
        outcomes.clear()
        rng = np.random.default_rng(7000 + seed)
        rho_ar, rho_rb = random_density(rng), random_density(rng)
        tl, nodes, mem = build_chain(["A", "R", "B"], [1, 2, 1], seed)
        entangle(tl, nodes["A"], mem["A"][0], nodes["R"], mem["R"][0], rho_ar)
        entangle(tl, nodes["R"], mem["R"][1], nodes["B"], mem["B"][0], rho_rb)
        schedule_swap(tl, nodes, "R", mem["R"][0], mem["R"][1], 10**6, "R")
        tl.run()
        rho = joint(tl.quantum_manager, [mem["A"][0].qstate_key, mem["B"][0].qstate_key])
        (m,) = {o[2] for o in outcomes if o[0] == "B"}
        disagreements += infer_beta(rho, rho_ar, rho_rb) != [MAP_TEXTBOOK[m]]
    assert disagreements > 0
