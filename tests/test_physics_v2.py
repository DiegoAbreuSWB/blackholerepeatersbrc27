"""Front A — physics profile nv_phenom_v2 (docs/ids/07_implementation_contracts.md).

Independent analytic checks: every reference formula is written here with NumPy (or in closed form) and never
reuses the code under test.

* Rozpedek et al., PRA 99, 052330 (2019), App. B single-qubit channels on random density matrices;
* time decay (a1, b1) of a stored Phi+ pair;
* per-attempt noise (a0, b0) on the stored qubit of the middle node of a 2-link chain, from the recorded
  attempt counts and times;
* readout: 'depolarizing' meas model (flip (1 - F_m)/2) and 'channel' readout mode (ensemble = trajectory mean),
  with the control-flip attack in both modes;
* transfer noise at interior nodes; one optical interface per node (sequential generation);
* photonic generation rejects the features it does not model; the nv_phenom_v2 profile.
"""
from __future__ import annotations

from types import SimpleNamespace

import networkx as nx
import numpy as np
import pandas as pd
import pytest
from sequence.kernel.quantum_manager.density_matrix import QuantumManagerDensity
from sequence.kernel.timeline import Timeline

import qra.experiments.sequence_net as sequence_net
from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.noise import (NoiseModel, apply_pauli_channel, dephasing_probs, depolarizing_probs,
                                readout_pauli_probs, rozpedek_probs)
from qra.physical.params import HardwareProfile, load_profile
from qra.quantum.fast_generation import QraFastBarretKokA
from qra.quantum.protocols import QraSwappingA, reservation_of

PHI_PLUS = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
Z1 = np.diag([1.0, -1.0]).astype(complex)
X1 = np.array([[0, 1], [1, 0]], dtype=complex)


# ---------------------------------------------------------------------------------------------
# Independent NumPy references
# ---------------------------------------------------------------------------------------------
def random_density(n: int, rng: np.random.Generator) -> np.ndarray:
    g = rng.normal(size=(2**n, 2**n)) + 1j * rng.normal(size=(2**n, 2**n))
    rho = g @ g.conj().T
    return rho / np.trace(rho)


def embed(op: np.ndarray, t: int, n: int) -> np.ndarray:
    out = np.ones((1, 1), dtype=complex)
    for i in range(n):
        out = np.kron(out, op if i == t else np.eye(2))
    return out


def ref_dephasing(rho, lam1, t, n):
    z = embed(Z1, t, n)
    return lam1 * rho + (1 - lam1) * z @ rho @ z


def ref_depolarizing(rho, lam2, t, n):
    """lam2 rho + (1 - lam2) I/2 (x) Tr_t rho, with an explicit partial trace."""
    r = rho.reshape([2] * (2 * n))
    red = np.trace(r, axis1=t, axis2=t + n)
    full = np.multiply.outer(red, np.eye(2) / 2)
    full = np.moveaxis(full, [2 * n - 2, 2 * n - 1], [t, n + t])
    return lam2 * rho + (1 - lam2) * full.reshape(2**n, 2**n)


def ref_readout(rho, q, t, n):
    z, x = embed(Z1, t, n), embed(X1, t, n)
    zx = z @ x
    return ((1 - q) ** 2 * rho + q * (1 - q) * (z @ rho @ z + x @ rho @ x)
            + q * q * zx @ rho @ zx.conj().T)


def through_qm(rho, n, t, probs):
    tl = Timeline(formalism="density_matrix")
    qm = tl.quantum_manager
    keys = [qm.new() for _ in range(n)]
    qm.set(keys, rho)
    apply_pauli_channel(qm, keys[t], probs)
    st = qm.get(keys[0])
    assert list(st.keys) == keys
    return np.asarray(st.state, dtype=complex)


def fid_phi_plus(rho) -> float:
    return float(np.real(PHI_PLUS.conj() @ rho @ PHI_PLUS))


def werner_fid_after_pauli(F, p_identity):
    """Werner state of fidelity F after a one-qubit Pauli channel with identity weight p_identity."""
    return p_identity * F + (1 - p_identity) * (1 - F) / 3


def werner_swap(F1, F2):
    return F1 * F2 + (1 - F1) * (1 - F2) / 3


def chain(hw, n, links=2, seed=7, **kw):
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(links + 1), hw, [(0, links)] * n, seed=seed,
                                   swap_failure_budget=None, window_ps=10**11, slot_ps=10**11, **kw))
    return ctrl, pd.DataFrame(ctrl.results())


FAST = HardwareProfile(raw_fidelity=1.0, memory_efficiency=0.9, generation_model="fast")


# ---------------------------------------------------------------------------------------------
# Profile fields and defaults
# ---------------------------------------------------------------------------------------------
def test_defaults_are_legacy():
    hw = HardwareProfile()
    assert (hw.noise_model, hw.meas_error_model, hw.readout_noise_mode) == ("legacy", "flip", "trajectory")
    assert hw.transfer_fidelity is None and hw.optical_interfaces_per_node is None
    assert hw.dephasing_per_attempt == hw.dephasing_rate_hz == hw.depolarizing_per_attempt == 0.0
    assert hw.depolarizing_rate_hz == 0.0
    assert NoiseModel.from_profile(hw) is None          # same rule as before: no noise source, no NoiseModel
    legacy = NoiseModel.from_profile(load_profile("configs/realistic.yaml"))
    assert legacy.model == "legacy" and legacy.readout_flip_prob == pytest.approx(0.05)
    assert not legacy.per_attempt_on and not legacy.readout_as_channel and legacy.transfer_fid is None


@pytest.mark.parametrize("kw", [dict(noise_model="rozpedek"), dict(meas_error_model="depolarizing"),
                                dict(readout_noise_mode="channel"), dict(transfer_fidelity=0.99)])
def test_new_options_switch_noise_on(kw):
    assert NoiseModel.from_profile(HardwareProfile(**kw)) is not None


@pytest.mark.parametrize("kw", [dict(noise_model="other"), dict(meas_error_model="x"),
                                dict(readout_noise_mode="x"), dict(transfer_fidelity=1.5),
                                dict(dephasing_per_attempt=0.01),                         # needs rozpedek
                                dict(noise_model="rozpedek", t_coherence_s=0.1),          # double counting
                                dict(noise_model="rozpedek", dephasing_rate_hz=-1.0)])
def test_invalid_noise_options_raise(kw):
    with pytest.raises(ValueError):
        NoiseModel.from_profile(HardwareProfile(**kw))


def test_load_profile_coerces_new_fields(tmp_path):
    p = tmp_path / "hw.yaml"
    # PyYAML reads 5e-4 (no dot) and quoted values as strings
    p.write_text("hardware:\n  noise_model: rozpedek\n  dephasing_per_attempt: 5e-4\n"
                 "  dephasing_rate_hz: '0.25'\n  depolarizing_per_attempt: 2e-4\n  depolarizing_rate_hz: 1\n"
                 "  meas_error_model: depolarizing\n  readout_noise_mode: channel\n"
                 "  transfer_fidelity: '9.604e-1'\n  optical_interfaces_per_node: '1'\n", encoding="utf-8")
    hw = load_profile(p)
    assert hw.dephasing_per_attempt == 5e-4 and isinstance(hw.dephasing_per_attempt, float)
    assert hw.dephasing_rate_hz == 0.25 and hw.depolarizing_per_attempt == 2e-4
    assert hw.depolarizing_rate_hz == 1.0 and isinstance(hw.depolarizing_rate_hz, float)
    assert hw.transfer_fidelity == pytest.approx(0.9604) and isinstance(hw.transfer_fidelity, float)
    assert hw.optical_interfaces_per_node == 1 and isinstance(hw.optical_interfaces_per_node, int)
    p.write_text("hardware:\n  transfer_fidelity: null\n  optical_interfaces_per_node: None\n", encoding="utf-8")
    hw = load_profile(p)
    assert hw.transfer_fidelity is None and hw.optical_interfaces_per_node is None


# ---------------------------------------------------------------------------------------------
# Channels (Rozpedek 2019, App. B, Eqs. 33-36) on random density matrices
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("n,t", [(1, 0), (2, 1), (3, 0), (3, 2)])
@pytest.mark.parametrize("a_n,b_n", [(0.3, 0.0), (0.0, 0.7), (0.05, 0.02), (2.0, 1.5)])
def test_rozpedek_channels_on_random_states(n, t, a_n, b_n):
    rng = np.random.default_rng(100 * n + t)
    rho = random_density(n, rng)
    lam1, lam2 = (1 + np.exp(-a_n)) / 2, np.exp(-b_n)
    ref_deph = ref_dephasing(rho, lam1, t, n)
    ref_depol = ref_depolarizing(rho, lam2, t, n)
    assert np.allclose(through_qm(rho, n, t, dephasing_probs(lam1)), ref_deph, atol=1e-12)
    assert np.allclose(through_qm(rho, n, t, depolarizing_probs(lam2)), ref_depol, atol=1e-12)
    both = ref_depolarizing(ref_dephasing(rho, lam1, t, n), lam2, t, n)
    assert np.allclose(through_qm(rho, n, t, rozpedek_probs(a_n, b_n)), both, atol=1e-12)
    assert abs(np.trace(both) - 1) < 1e-12


@pytest.mark.parametrize("q", [0.0, 0.025, 0.1, 0.5])
def test_readout_pauli_channel_is_the_flip_average(q):
    rng = np.random.default_rng(5)
    rho = random_density(2, rng)
    assert np.allclose(through_qm(rho, 2, 1, readout_pauli_probs(q)), ref_readout(rho, q, 1, 2), atol=1e-12)


@pytest.mark.parametrize("a1,b1,t_s", [(1 / 3, 1 / 3, 0.05), (10.0, 0.0, 0.03), (0.0, 4.0, 0.2), (2.0, 1.0, 1.0)])
def test_time_decay_of_stored_phi_plus(a1, b1, t_s):
    """Both qubits of Phi+ idle t: F = lam2^2 (1 + e^{-2 a1 t})/2 + (1 - lam2^2)/4, lam2 = e^{-b1 t}."""
    nm = NoiseModel(model="rozpedek", dephasing_rate_hz=a1, depolarizing_rate_hz=b1)
    tl = Timeline(formalism="density_matrix")
    qm = tl.quantum_manager
    mems = [SimpleNamespace(timeline=tl, qstate_key=qm.new(), _qra_last_update=0) for _ in range(2)]
    qm.set([m.qstate_key for m in mems], np.outer(PHI_PLUS, PHI_PLUS.conj()))
    t_ps = int(round(t_s * 1e12))
    for m in mems:      # lazy application in uneven steps must equal one step (semigroup)
        nm.decohere(m, t_ps // 3)
        nm.decohere(m, t_ps)
    rho = np.asarray(qm.get(mems[0].qstate_key).state)
    lam2 = np.exp(-b1 * t_ps * 1e-12)
    expected = lam2**2 * (1 + np.exp(-2 * a1 * t_ps * 1e-12)) / 2 + (1 - lam2**2) / 4
    assert fid_phi_plus(rho) == pytest.approx(expected, abs=1e-12)


# ---------------------------------------------------------------------------------------------
# Per-attempt noise on the stored qubit of the middle node (a0, b0)
# ---------------------------------------------------------------------------------------------
@pytest.fixture
def herald_log(monkeypatch):
    log = []
    orig = QraFastBarretKokA._herald

    def recording(self, t_click, n_fail):
        if self in self.owner.protocols and self._remote_protocol() is not None:
            res = reservation_of(self)
            log.append(dict(rid=getattr(res, "identity", None), u=self.owner.name, v=self.remote_node_name,
                            t_ini=self._qra_t_ini, t_herald=self.owner.timeline.now(), t_click=t_click,
                            n=n_fail + 1))
        orig(self, t_click, n_fail)
    monkeypatch.setattr(QraFastBarretKokA, "_herald", recording)
    return log


@pytest.mark.parametrize("a1,b1", [(40.0, 0.0), (0.0, 25.0), (30.0, 20.0)])
def test_storage_time_noise_through_run_sequence(herald_log, a1, b1):
    """a1/b1 wired from the profile to every stored qubit (2-link chain, no other noise source).

    All channels are Pauli channels on Bell-diagonal states, so with a perfect swap they add up over the
    four qubits: F = Lam2 (1 + e^{-a1 T})/2 + (1 - Lam2)/4, Lam2 = e^{-b1 T}, T = total storage time (middle
    qubits from their click to the swap, end qubits from their click to the delivery).
    """
    hw = FAST.with_(memory_efficiency=0.3, noise_model="rozpedek", dephasing_rate_hz=a1, depolarizing_rate_hz=b1)
    ctrl, df = chain(hw, 10)
    assert (df.outcome == "SUCCESS").all()
    log = pd.DataFrame(herald_log)
    swaps = pd.DataFrame(ctrl.swap_log)
    for r in df.itertuples():
        clicks = log.loc[log.rid == r.rid, "t_click"].to_numpy()
        assert len(clicks) == 2
        t_swap = swaps.loc[swaps.request_id == r.rid, "t_ps"].item()
        t_s = ((t_swap - clicks).sum() + (r.t_done - clicks).sum()) * 1e-12
        lam2 = np.exp(-b1 * t_s)
        expected = lam2 * (1 + np.exp(-a1 * t_s)) / 2 + (1 - lam2) / 4
        assert expected < 0.999
        assert r.del_F_phi_plus == pytest.approx(expected, abs=1e-9)


@pytest.mark.parametrize("interfaces", [None, 1])
def test_per_attempt_noise_on_middle_node_matches_attempt_counts(herald_log, interfaces):
    a0, b0 = 0.02, 0.008
    hw = FAST.with_(memory_efficiency=0.4, noise_model="rozpedek", dephasing_per_attempt=a0,
                    depolarizing_per_attempt=b0, optical_interfaces_per_node=interfaces)
    _, df = chain(hw, 12)
    assert (df.outcome == "SUCCESS").all()
    log = pd.DataFrame(herald_log)
    checked = 0
    for rid, g in log.groupby("rid"):
        assert len(g) == 2
        first, second = g.sort_values("t_herald").itertuples()
        # the first pair's qubit at node 1 is stored (born at its click) while the second link attempts
        span = second.t_herald - second.t_ini
        n_eff = second.n * (second.t_herald - max(first.t_click, second.t_ini)) / span
        if interfaces == 1:
            assert first.t_click <= second.t_ini and n_eff == second.n     # sequential: every attempt counts
        lam1, lam2 = (1 + np.exp(-a0 * n_eff)) / 2, np.exp(-b0 * n_eff)
        expected = lam2 * lam1 + (1 - lam2) / 4
        assert df.loc[df.rid == rid, "del_F_phi_plus"].item() == pytest.approx(expected, abs=1e-9)
        checked += expected < 0.999
    assert checked >= 6


def test_per_attempt_noise_spares_end_nodes_of_a_single_link():
    hw = FAST.with_(memory_efficiency=0.3, noise_model="rozpedek", dephasing_per_attempt=0.05,
                    depolarizing_per_attempt=0.05)
    _, df = chain(hw, 4, links=1)
    assert np.allclose(df.del_F_phi_plus, 1.0, atol=1e-12)


# ---------------------------------------------------------------------------------------------
# Readout error models and modes
# ---------------------------------------------------------------------------------------------
def test_depolarizing_meas_model_trajectory_mean():
    fm, n = 0.8, 300
    q = (1 - fm) / 2
    _, df = chain(FAST.with_(meas_fidelity=fm, meas_error_model="depolarizing"), n)
    f = df.del_F_phi_plus.to_numpy()
    assert set(np.round(f, 9)) <= {0.0, 1.0}
    p = (1 - q) ** 2
    assert f.mean() == pytest.approx(p, abs=4 * np.sqrt(p * (1 - p) / n))


@pytest.mark.parametrize("model,q", [("flip", 0.2), ("depolarizing", 0.1)])
def test_channel_readout_is_deterministic_and_equals_trajectory_mean(model, q):
    hw = FAST.with_(meas_fidelity=0.8, meas_error_model=model)
    _, chan = chain(hw.with_(readout_noise_mode="channel"), 8)
    assert np.allclose(chan.del_F_phi_plus, (1 - q) ** 2, atol=1e-12)
    n = 200
    _, traj = chain(hw, n, seed=11)
    p = (1 - q) ** 2
    assert traj.del_F_phi_plus.mean() == pytest.approx(chan.del_F_phi_plus.mean(), abs=4 * np.sqrt(p * (1 - p) / n))


def test_channel_readout_with_noisy_inputs_matches_werner_formula():
    f0, fg, fm = 0.9, 0.98, 0.95
    q = (1 - fm) / 2
    hw = FAST.with_(raw_fidelity=f0, gate_fidelity=fg, meas_fidelity=fm, meas_error_model="depolarizing",
                    readout_noise_mode="channel")
    _, df = chain(hw, 5)
    f = werner_swap(f0, f0)
    f = fg * f + (1 - fg) / 4
    f = werner_fid_after_pauli(f, (1 - q) ** 2)
    assert np.allclose(df.del_F_phi_plus, f, atol=1e-9)


class SwapBits(list):
    true: list

    def __init__(self):
        super().__init__()
        self.true = []


@pytest.fixture
def swap_bits(monkeypatch):
    """Bits sent by each swap (qra_meas_bits); swap_bits.true holds the true BSM outcome "m0m1" (None if no BSM)."""
    bits, circuits = SwapBits(), []
    orig, orig_run = QraSwappingA.start, QuantumManagerDensity.run_circuit

    def run_circuit(self, circuit, keys, meas_samp=None):
        res = orig_run(self, circuit, keys, meas_samp)
        circuits.append((keys, res))
        return res

    def recording(self):
        circuits.clear()
        orig(self)
        bits.append(self.qra_meas_bits)
        keys = [self.left_memo.qstate_key, self.right_memo.qstate_key]
        true = [res for k, res in circuits if list(k) == keys]
        bits.true.append("".join(str(int(true[-1][k])) for k in keys) if true else None)
    monkeypatch.setattr(QraSwappingA, "start", recording)
    monkeypatch.setattr(QuantumManagerDensity, "run_circuit", run_circuit)
    return bits



@pytest.mark.parametrize("mode", ["trajectory", "channel"])
def test_control_flip_attack_in_both_readout_modes(swap_bits, mode):
    fm = 0.9
    q = (1 - fm) / 2
    hw = FAST.with_(meas_fidelity=fm, meas_error_model="depolarizing", readout_noise_mode=mode)
    pol = {1: dict(variant="control", control_mode="flip", targets=frozenset({"n0"}), seed=1)}
    n = 60
    _, df = chain(hw, n, policies=pol)
    assert (df.outcome == "SUCCESS").all() and (df.triggered >= 1).all()
    # the flipped m0 adds a Z error; the readout Z error (prob. q(1-q)) is the only way back to Phi+
    if mode == "channel":
        assert np.allclose(df.del_F_phi_plus, q * (1 - q), atol=1e-12)
    else:
        assert set(np.round(df.del_F_phi_plus, 9)) <= {0.0, 1.0}
        assert df.del_F_phi_plus.mean() < 0.2
    assert len(swap_bits) == n and all(b in ("00", "01", "10", "11") for b in swap_bits)
    if mode == "channel":       # true bits are sent, except m0 flipped by the attack
        assert swap_bits == [f"{1 - int(t[0])}{t[1]}" for t in swap_bits.true]
        assert len(set(swap_bits)) >= 3


@pytest.mark.parametrize("flip", [0, 1])
def test_meas_bits_are_the_bits_sent(swap_bits, flip):
    """Error-free readout: honest swaps send the true outcome "m0m1"; control-flip sends m0 inverted."""
    pol = {1: dict(variant="control", control_mode="flip", targets=frozenset({"n0"}), seed=1)} if flip else {}
    _, df = chain(FAST, 40, policies=pol)
    assert (df.outcome == "SUCCESS").all() and len(swap_bits) == 40 and None not in swap_bits.true
    assert swap_bits == [f"{int(t[0]) ^ flip}{t[1]}" for t in swap_bits.true]
    assert len(set(swap_bits)) == 4         # m0 and m1 both vary, so their order is checked too


def test_meas_bits_none_when_nothing_is_sent(swap_bits):
    pol = {1: dict(variant="control", control_mode="drop", targets=frozenset({"n0"}), seed=1)}
    run_sequence(RunSpec(nx.path_graph(3), FAST, [(0, 2)] * 3, seed=2, policies=pol, window_ps=10**9))
    assert swap_bits and all(b is None for b in swap_bits)


# ---------------------------------------------------------------------------------------------
# Transfer noise at interior nodes
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("gm", ["fast", "photonic"])
def test_transfer_noise_only_at_interior_nodes(gm):
    t = 0.9
    hw = FAST.with_(transfer_fidelity=t, generation_model=gm)
    _, one = chain(hw, 3, links=1)
    assert np.allclose(one.del_F_phi_plus, 1.0, atol=1e-12)     # end nodes never transfer
    _, two = chain(hw, 3, links=2)
    f = (1 + 3 * t) / 4                                          # Phi+ with one qubit depolarized
    assert np.allclose(two.del_F_phi_plus, werner_swap(f, f), atol=1e-9)


# ---------------------------------------------------------------------------------------------
# One optical interface per node: sequential generation
# ---------------------------------------------------------------------------------------------
def test_single_interface_is_slower_than_unlimited():
    hw = FAST.with_(memory_efficiency=0.3)
    _, par = chain(hw, 100)
    _, seq = chain(hw.with_(optical_interfaces_per_node=1), 100)
    assert (par.outcome == "SUCCESS").all() and (seq.outcome == "SUCCESS").all()
    # E[T1 + T2] / E[max(T1, T2)] = 4/3 for i.i.d. exponential link times
    assert seq.latency_ps.mean() > 1.15 * par.latency_ps.mean()


def _overlaps(log: pd.DataFrame) -> int:
    rows = [(nd, r.t_ini, r.t_herald) for r in log.itertuples() for nd in (r.u, r.v)]
    count = 0
    for _, g in pd.DataFrame(rows, columns=["node", "t_ini", "t_herald"]).groupby("node"):
        g = g.sort_values(["t_ini", "t_herald"])
        count += int((g.t_ini.to_numpy()[1:] < g.t_herald.to_numpy()[:-1]).sum())
    return count


@pytest.mark.parametrize("interfaces", [None, 1])
def test_single_interface_never_overlaps_attempt_intervals(herald_log, interfaces):
    hw = FAST.with_(memory_efficiency=0.3, optical_interfaces_per_node=interfaces)
    _, df = chain(hw, 25, links=3)
    assert (df.outcome == "SUCCESS").all()
    log = pd.DataFrame(herald_log)
    assert len(log) >= 75
    if interfaces == 1:
        assert _overlaps(log) == 0
    else:
        assert _overlaps(log) > 0      # the check is not vacuous: parallel links overlap at interior nodes


def test_two_interfaces_do_not_constrain_a_chain(herald_log):
    """Each node of a chain uses at most two links per reservation: k = 2 must equal unlimited interfaces,
    with parallel (overlapping) generation at interior nodes, while k = 1 serializes it."""
    hw = FAST.with_(memory_efficiency=0.3)
    runs = {}
    for k in (None, 2, 1):
        herald_log.clear()
        _, df = chain(hw.with_(optical_interfaces_per_node=k), 15, links=3)
        assert (df.outcome == "SUCCESS").all()
        runs[k] = (df, pd.DataFrame(herald_log))
    pd.testing.assert_frame_equal(runs[2][0], runs[None][0])
    pd.testing.assert_frame_equal(runs[2][1], runs[None][1])
    assert _overlaps(runs[2][1]) > 0 and _overlaps(runs[1][1]) == 0
    assert runs[1][0].latency_ps.mean() > runs[2][0].latency_ps.mean()


MS = 10**9


@pytest.fixture
def start_log(monkeypatch):
    """Every primary fast-BK start: node pair, start() time, first attempt t_ini and planned herald."""
    log = []
    orig = QraFastBarretKokA.start

    def recording(self):
        orig(self)
        if self.primary and self._qra_t_ini is not None:
            res = reservation_of(self)
            log.append(dict(rid=getattr(res, "identity", None), u=self.owner.name, v=self.remote_node_name,
                            t_start=self.owner.timeline.now(), t_ini=self._qra_t_ini, t_herald=self._qra_t_herald))
    monkeypatch.setattr(QraFastBarretKokA, "start", recording)
    return log


def run_at(monkeypatch, hw, pairs, windows, seed):
    """Path 0-1-2 with requests (src, dst) whose reservation windows [t_start, t_end] are given (may overlap)."""
    orig = sequence_net.Request

    def request(rid, src, dst, t_issue, t_start, t_end, route):
        t0, t1 = windows[rid]
        return orig(rid, src, dst, 10**6, t0, t1, route)
    monkeypatch.setattr(sequence_net, "Request", request)
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(3), hw, pairs, seed=seed, swap_failure_budget=None))
    return pd.DataFrame(ctrl.results())


SLOW_K1 = HardwareProfile(raw_fidelity=1.0, memory_efficiency=0.04, generation_model="fast",
                          optical_interfaces_per_node=1)


def test_single_interface_with_overlapping_reservations(monkeypatch, herald_log, start_log):
    """A=(0,1) attempts for a long time; B=(1,2) waits behind it at node 1 and times out; C=(1,2) starts later.

    Tearing B down must not free node 1's interface while A is still attempting: C waits for A's herald.
    """
    windows = {0: (2 * MS, 400 * MS), 1: (4 * MS, 6 * MS), 2: (9 * MS, 400 * MS)}
    waited = 0
    for seed in range(4):
        herald_log.clear(), start_log.clear()
        df = run_at(monkeypatch, SLOW_K1, [(0, 1), (1, 2), (1, 2)], windows, seed)
        assert list(df.outcome) == ["SUCCESS", "TIMEOUT", "SUCCESS"]
        log = pd.DataFrame(herald_log)
        assert set(log.rid) == {0, 2} and _overlaps(log) == 0
        st = pd.DataFrame(start_log).set_index("rid")
        a, c = st.loc[0], st.loc[2]
        if a.t_herald > c.t_start:
            assert c.t_ini == a.t_herald
            waited += 1
    assert waited >= 2


def test_single_interface_is_released_by_teardown(monkeypatch, start_log):
    """A=(0,1) times out before its planned herald; C=(1,2) starting afterwards must not wait for that herald."""
    windows = {0: (2 * MS, 4 * MS), 1: (9 * MS, 400 * MS)}
    released = 0
    for seed in range(4):
        start_log.clear()
        df = run_at(monkeypatch, SLOW_K1, [(0, 1), (1, 2)], windows, seed)
        st = pd.DataFrame(start_log).set_index("rid")
        a, c = st.loc[0], st.loc[1]
        assert df.outcome[1] == "SUCCESS" and c.t_start >= 9 * MS
        if df.outcome[0] == "TIMEOUT" and a.t_herald > c.t_start:
            assert c.t_ini == c.t_start
            released += 1
    assert released >= 2


@pytest.mark.parametrize("k", [0, -1])
def test_invalid_interface_count_raises(k):
    with pytest.raises(ValueError):
        run_sequence(RunSpec(nx.path_graph(2), FAST.with_(optical_interfaces_per_node=k), [(0, 1)], seed=1))


# ---------------------------------------------------------------------------------------------
# Photonic generation: unsupported features are rejected, not ignored
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("kw", [dict(optical_interfaces_per_node=1),
                                dict(noise_model="rozpedek", dephasing_per_attempt=1e-3),
                                dict(noise_model="rozpedek", depolarizing_per_attempt=1e-3)])
def test_photonic_rejects_fast_only_features(kw):
    hw = HardwareProfile(generation_model="photonic", **kw)
    with pytest.raises(NotImplementedError):
        run_sequence(RunSpec(nx.path_graph(2), hw, [(0, 1)], seed=1))


# ---------------------------------------------------------------------------------------------
# Profile nv_phenom_v2
# ---------------------------------------------------------------------------------------------
def test_nv_phenom_v2_profile_loads_and_delivers():
    hw = load_profile("configs/nv_phenom_v2.yaml")
    assert hw.name == "nv_phenom_v2" and hw.generation_model == "fast" and hw.noise_model == "rozpedek"
    assert hw.dephasing_per_attempt == pytest.approx(1 / 2000) and hw.depolarizing_per_attempt == pytest.approx(1 / 5000)
    assert hw.dephasing_rate_hz == pytest.approx(1 / 3) and hw.depolarizing_rate_hz == pytest.approx(1 / 3)
    assert hw.transfer_fidelity == pytest.approx(0.98**2) and hw.optical_interfaces_per_node == 1
    assert (hw.meas_error_model, hw.readout_noise_mode) == ("depolarizing", "channel")
    assert hw.t_coherence_s <= 0 and hw.memory_cutoff_s > 0
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(3), hw, [(0, 2)] * 4, seed=3, swap_failure_budget=None,
                                   window_ps=10**12, slot_ps=10**9))
    df = pd.DataFrame(ctrl.results())
    ok = df[df.outcome == "SUCCESS"]
    assert len(ok) >= 3
    assert ((ok.del_F_phi_plus > 0.25) & (ok.del_F_phi_plus < 1)).all()
