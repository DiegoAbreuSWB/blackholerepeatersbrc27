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
"""
from __future__ import annotations

from math import exp

import numpy as np

from ..quantum.bell import PAULI, op_on


def pauli_idle_probs(t_s: float, t_coh_s: float, errors=(1 / 3, 1 / 3, 1 / 3)) -> dict[str, float]:
    if t_coh_s is None or t_coh_s <= 0 or t_s <= 0:
        return {"I": 1.0, "X": 0.0, "Y": 0.0, "Z": 0.0}
    rate = 1.0 / t_coh_s
    x, y, z = (rate * e for e in errors)
    a, b, c = exp(-2 * (x + y) * t_s), exp(-2 * (x + z) * t_s), exp(-2 * (z + y) * t_s)
    return {"I": (1 + a + b + c) / 4, "X": (1 - a - b + c) / 4,
            "Y": (1 - a + b - c) / 4, "Z": (1 + a - b - c) / 4}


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
                 gate_fid: float = 1.0, meas_fid: float = 1.0):
        self.t_coh = t_coherence_s
        self.errors = tuple(errors)
        self.gate_fid = gate_fid
        self.meas_fid = meas_fid

    @property
    def decoherence_on(self) -> bool:
        return self.t_coh is not None and self.t_coh > 0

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
            apply_pauli_channel(memory.timeline.quantum_manager, memory.qstate_key,
                                pauli_idle_probs(dt, self.t_coh, self.errors))
        memory._qra_last_update = now_ps
