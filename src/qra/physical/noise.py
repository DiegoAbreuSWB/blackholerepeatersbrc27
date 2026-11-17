"""Explicit noise channels applied to SeQUeNCe density-matrix states (qra extension).

SeQUeNCe 1.3.1 applies *no* time-dependent decoherence in the ket/density-matrix formalisms
(coherence time only triggers a hard expiry). This module adds:

* memory idling: single-qubit Pauli channel with the same rate model SeQUeNCe uses for its
  Bell-diagonal formalism (``sequence.components.memory._p_id`` etc.), applied lazily to a memory
  qubit for the time elapsed since its last update (exact for Markovian Pauli channels, because the
  channel on one qubit commutes with operations on other qubits);
* BSM gate noise: two-qubit depolarizing channel on the two memories measured, p = 1 - gate_fid;
* BSM measurement noise: each reported outcome bit flipped with p = 1 - meas_fid.

With these, the circuit-level swap reproduces SeQUeNCe's analytical BDS swapping formula
(validated in tests/test_memory_decoherence.py).

``noise_model="rozpedek"`` (profile nv_phenom_v2, docs/physical_parameters_v2.md) replaces the idle channel
by the nuclear-spin noise of Rozpedek et al., PRA 99, 052330 (2019), App. B (Eqs. 33-37), on one qubit:

* dephasing    rho -> l1 rho + (1 - l1) Z rho Z,  l1 = (1 + e^{-a n})/2;
* depolarizing rho -> l2 rho + (1 - l2) I/2,      l2 = e^{-b n};

with a n = a1 t, b n = b1 t per second of storage (applied lazily, like the legacy channel) and
a n = a0 n, b n = b0 n per entanglement attempt of the node that stores the qubit (applied by the fast
generator at each herald). Every channel here is a Pauli channel, so all of them commute with each other
and with the Pauli corrections; only BSMs need the memory to be brought up to date first.

Readout: ``meas_error_model`` sets the flip probability q (``flip``: 1 - F_m; ``depolarizing``: F_m is the
parameter of a depolarizing channel before the measurement, q = (1 - F_m)/2); ``readout_noise_mode``
``trajectory`` samples the flips, ``channel`` sends the true bits and applies the average effect of the
flips on the corrected destination qubit (m0 <-> Z, m1 <-> X).
"""
from __future__ import annotations

from math import exp

import numpy as np

from ..quantum.bell import PAULI, op_on

NOISE_MODELS = ("legacy", "rozpedek")
MEAS_ERROR_MODELS = ("flip", "depolarizing")
READOUT_NOISE_MODES = ("trajectory", "channel")


def pauli_idle_probs(t_s: float, t_coh_s: float, errors=(1 / 3, 1 / 3, 1 / 3)) -> dict[str, float]:
    if t_coh_s is None or t_coh_s <= 0 or t_s <= 0:
        return {"I": 1.0, "X": 0.0, "Y": 0.0, "Z": 0.0}
    rate = 1.0 / t_coh_s
    x, y, z = (rate * e for e in errors)
    a, b, c = exp(-2 * (x + y) * t_s), exp(-2 * (x + z) * t_s), exp(-2 * (z + y) * t_s)
    return {"I": (1 + a + b + c) / 4, "X": (1 - a - b + c) / 4,
            "Y": (1 - a + b - c) / 4, "Z": (1 + a - b - c) / 4}


def dephasing_probs(lam1: float) -> dict[str, float]:
    """rho -> lam1 rho + (1 - lam1) Z rho Z as a Pauli channel."""
    return {"I": lam1, "X": 0.0, "Y": 0.0, "Z": 1.0 - lam1}


def depolarizing_probs(lam2: float) -> dict[str, float]:
    """rho -> lam2 rho + (1 - lam2) I/2 (x) Tr_q rho as a Pauli channel (uniform twirl = I/2)."""
    e = (1.0 - lam2) / 4
    return {"I": 1.0 - 3 * e, "X": e, "Y": e, "Z": e}


def rozpedek_probs(a_n: float, b_n: float) -> dict[str, float]:
    """Dephasing with exponent a_n followed by depolarizing with exponent b_n (Rozpedek 2019, Eqs. 33-36).

    lam1 = (1 + e^{-a_n})/2, lam2 = e^{-b_n}; the two Pauli channels commute, and their composition is the
    Pauli channel below (Z.Z = I, Z.X ~ Y, Z.Y ~ X).
    """
    lam1 = (1.0 + exp(-a_n)) / 2
    e = (1.0 - exp(-b_n)) / 4
    return {"I": lam1 * (1 - 3 * e) + (1 - lam1) * e, "X": e, "Y": e,
            "Z": lam1 * e + (1 - lam1) * (1 - 3 * e)}


def readout_pauli_probs(q: float) -> dict[str, float]:
    """Average effect of independent flips (prob. q) of both BSM bits on the corrected qubit:
    m0 flipped -> Z error, m1 flipped -> X error, both -> ZX (= Y up to a phase)."""
    return {"I": (1 - q) ** 2, "X": q * (1 - q), "Y": q * q, "Z": q * (1 - q)}


def _apply_on_keys(qm, keys: list[int], fn) -> None:
    """Apply fn(rho, idx_list, n) -> rho' to the (merged) joint state containing `keys`.

    If the keys live in different product factors (e.g. the two halves of a BSM before it is
    performed), the factors are first merged into one state by tensor product.
    """
    all_keys: list[int] = []
    rho = np.ones((1, 1), dtype=complex)
    for k in keys:
        if k in all_keys:
            continue
        st = qm.get(k)
        all_keys += list(st.keys)
        rho = np.kron(rho, np.asarray(st.state, dtype=complex))
    idx = [all_keys.index(k) for k in keys]
    qm.set(all_keys, fn(rho, idx, len(all_keys)))


def apply_pauli_channel(qm, key: int, probs: dict[str, float]) -> None:
    if probs.get("I", 1.0) >= 1.0:
        return

    def fn(rho, idx, n):
        out = np.zeros_like(rho)
        for name, p in probs.items():
            if p > 0:
                U = op_on(PAULI[name], idx, n)
                out = out + p * (U @ rho @ U.conj().T)
        return out
    _apply_on_keys(qm, [key], fn)


def apply_two_qubit_depolarizing(qm, keys: list[int], p: float) -> None:
    if p <= 0:
        return

    def fn(rho, idx, n):
        acc = np.zeros_like(rho)
        for a in "IXYZ":
            for b in "IXYZ":
                U = op_on(np.kron(PAULI[a], PAULI[b]), idx, n)
                acc = acc + U @ rho @ U.conj().T
        return (1 - p) * rho + p * acc / 16
    _apply_on_keys(qm, keys, fn)


class NoiseModel:
    """Lazily-applied memory decoherence + BSM imperfections, configured from a HardwareProfile."""

    def __init__(self, t_coherence_s: float = -1, errors=(1 / 3, 1 / 3, 1 / 3),
                 gate_fid: float = 1.0, meas_fid: float = 1.0, *, model: str = "legacy",
                 dephasing_per_attempt: float = 0.0, dephasing_rate_hz: float = 0.0,
                 depolarizing_per_attempt: float = 0.0, depolarizing_rate_hz: float = 0.0,
                 meas_error_model: str = "flip", readout_mode: str = "trajectory",
                 transfer_fid: float | None = None):
        self.t_coh = t_coherence_s
        self.errors = tuple(errors)
        self.gate_fid = gate_fid
        self.meas_fid = meas_fid
        if model not in NOISE_MODELS:
            raise ValueError(f"noise_model must be one of {NOISE_MODELS}, got {model!r}")
        if meas_error_model not in MEAS_ERROR_MODELS:
            raise ValueError(f"meas_error_model must be one of {MEAS_ERROR_MODELS}, got {meas_error_model!r}")
        if readout_mode not in READOUT_NOISE_MODES:
            raise ValueError(f"readout_noise_mode must be one of {READOUT_NOISE_MODES}, got {readout_mode!r}")
        rates = (dephasing_per_attempt, dephasing_rate_hz, depolarizing_per_attempt, depolarizing_rate_hz)
        if any(r < 0 for r in rates):
            raise ValueError("Rozpedek noise parameters (a0, a1, b0, b1) must be >= 0")
        if model == "legacy" and any(r > 0 for r in rates):
            raise ValueError("dephasing_*/depolarizing_* parameters require noise_model='rozpedek'")
        if model == "rozpedek" and t_coherence_s is not None and t_coherence_s > 0:
            raise ValueError("noise_model='rozpedek' replaces the t_coherence_s idle channel: set t_coherence_s <= 0")
        if transfer_fid is not None and not 0.0 <= transfer_fid <= 1.0:
            raise ValueError(f"transfer_fidelity must be in [0, 1], got {transfer_fid}")
        self.model = model
        self.a0, self.a1 = dephasing_per_attempt, dephasing_rate_hz
        self.b0, self.b1 = depolarizing_per_attempt, depolarizing_rate_hz
        self.meas_error_model = meas_error_model
        self.readout_mode = readout_mode
        self.transfer_fid = transfer_fid

    @classmethod
    def from_profile(cls, hw) -> "NoiseModel | None":
        """NoiseModel for a HardwareProfile, or None when the profile has no noise source at all
        (legacy rule: no decoherence, perfect gates and readout; the new options also switch it on)."""
        rates = (hw.dephasing_per_attempt, hw.dephasing_rate_hz, hw.depolarizing_per_attempt, hw.depolarizing_rate_hz)
        active = ((hw.t_coherence_s or 0) > 0 or hw.gate_fidelity < 1 or hw.meas_fidelity < 1
                  or hw.noise_model != "legacy" or hw.meas_error_model != "flip"
                  or hw.readout_noise_mode != "trajectory" or hw.transfer_fidelity is not None
                  or any(r != 0 for r in rates))
        if not active:
            return None
        return cls(hw.t_coherence_s, hw.decoherence_errors, hw.gate_fidelity, hw.meas_fidelity,
                   model=hw.noise_model, dephasing_per_attempt=hw.dephasing_per_attempt,
                   dephasing_rate_hz=hw.dephasing_rate_hz, depolarizing_per_attempt=hw.depolarizing_per_attempt,
                   depolarizing_rate_hz=hw.depolarizing_rate_hz, meas_error_model=hw.meas_error_model,
                   readout_mode=hw.readout_noise_mode, transfer_fid=hw.transfer_fidelity)

    @property
    def decoherence_on(self) -> bool:
        if self.model == "rozpedek":
            return self.a1 > 0 or self.b1 > 0
        return self.t_coh is not None and self.t_coh > 0

    @property
    def per_attempt_on(self) -> bool:
        return self.a0 > 0 or self.b0 > 0

    @property
    def readout_flip_prob(self) -> float:
        """q = probability that one reported BSM bit is wrong."""
        if self.meas_error_model == "depolarizing":
            return (1 - self.meas_fid) / 2
        return 1 - self.meas_fid

    @property
    def readout_as_channel(self) -> bool:
        return self.readout_mode == "channel"

    def touch(self, memory, now_ps: int) -> None:
        """Mark a freshly (re)initialized memory as up to date at `now_ps`."""
        memory._qra_last_update = now_ps

    def decohere(self, memory, now_ps: int) -> None:
        last = getattr(memory, "_qra_last_update", None)
        if last is None:
            memory._qra_last_update = now_ps
            return
        dt = (now_ps - last) * 1e-12
        if self.decoherence_on and dt > 0:
            if self.model == "rozpedek":
                probs = rozpedek_probs(self.a1 * dt, self.b1 * dt)
            else:
                probs = pauli_idle_probs(dt, self.t_coh, self.errors)
            apply_pauli_channel(memory.timeline.quantum_manager, memory.qstate_key, probs)
        memory._qra_last_update = now_ps

    def attempt_noise(self, memory, n_attempts: float) -> None:
        """Interaction noise of `n_attempts` entanglement attempts on a stored qubit (a0, b0)."""
        if n_attempts > 0 and self.per_attempt_on:
            apply_pauli_channel(memory.timeline.quantum_manager, memory.qstate_key,
                                rozpedek_probs(self.a0 * n_attempts, self.b0 * n_attempts))

    def transfer(self, memory) -> None:
        """Electron -> storage transfer: single-qubit depolarizing with lambda = transfer_fid."""
        if self.transfer_fid is not None and self.transfer_fid < 1:
            apply_pauli_channel(memory.timeline.quantum_manager, memory.qstate_key,
                                depolarizing_probs(self.transfer_fid))

    def readout_channel(self, memory) -> None:
        """Readout errors as a channel on the corrected destination qubit (readout_noise_mode='channel')."""
        q = self.readout_flip_prob
        if q > 0:
            apply_pauli_channel(memory.timeline.quantum_manager, memory.qstate_key, readout_pauli_probs(q))
