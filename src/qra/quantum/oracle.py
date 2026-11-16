"""Independent four-qubit reference model of entanglement swapping (NumPy only).

Qubit order: 0 = A, 1 = R1 (R's memory paired with A), 2 = R2 (R's memory paired with B), 3 = B.

Two equivalent descriptions are provided:

* ``bell_projection``: project (R1, R2) onto each of the four Bell states (textbook BSM).
* ``circuit_bsm``: CNOT(R1 -> R2), H(R1), computational-basis measurement of R1 (m0) and R2 (m1),
  followed by the Pauli-frame correction Z^m0 X^m1 on B. This is the circuit SeQUeNCe's
  ``EntanglementSwappingA_Circuit`` uses, written here from scratch so it can serve as an oracle.

Nothing in this module imports SeQUeNCe.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .bell import (BELL_ORDER, KET, H, X, Z, I2, bell_dm, depolarize_two, dm, op_on,
                   partial_trace_keep)

N = 4
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)


def initial_state(rho_ar: np.ndarray | None = None, rho_rb: np.ndarray | None = None) -> np.ndarray:
    """rho_{A,R1} ⊗ rho_{R2,B}; defaults to |Phi+><Phi+| ⊗ |Phi+><Phi+|."""
    rho_ar = bell_dm("phi+") if rho_ar is None else np.asarray(rho_ar, dtype=complex)
    rho_rb = bell_dm("phi+") if rho_rb is None else np.asarray(rho_rb, dtype=complex)
    return np.kron(rho_ar, rho_rb)


@dataclass
class BranchResult:
    label: str
    probability: float
    rho_ab: np.ndarray  # conditional, normalized state of (A, B)


def bell_projection(rho: np.ndarray) -> list[BranchResult]:
    """Project qubits (R1, R2) onto each Bell state; return probabilities and conditional AB states."""
    out = []
    for name in BELL_ORDER:
        P = op_on(bell_dm(name), [1, 2], N)
        post = P @ rho @ P
        p = float(np.real(np.trace(post)))
        rho_ab = partial_trace_keep(post, [0, 3], N) / p if p > 1e-15 else np.zeros((4, 4), complex)
        out.append(BranchResult(name, p, rho_ab))
    return out


def correction_for(m0: int, m1: int) -> np.ndarray:
    """Pauli-frame correction applied on B for outcome (m0 on R1, m1 on R2): Z^m0 X^m1."""
    U = I2
    if m1:
        U = X @ U
    if m0:
        U = Z @ U
    return U


def circuit_bsm(rho: np.ndarray, apply_correction: bool = True,
                correction_map=None, meas_flip: tuple[int, int] = (0, 0)) -> list[BranchResult]:
    """Circuit-based BSM on (R1, R2) with optional Pauli correction on B.

    Args:
        rho: 16x16 state of (A, R1, R2, B).
        apply_correction: apply Z^m0 X^m1 on B (default True).
        correction_map: optional callable (m0, m1) -> 2x2 unitary to replace the correct map
            (used to build "wrong correction" negative controls).
        meas_flip: classical bit flips applied to the *reported* outcomes (measurement error model).
    """
    U = op_on(CNOT, [1, 2], N)
    U = op_on(H, [1], N) @ U
    rho = U @ rho @ U.conj().T
    out = []
    for m0 in (0, 1):
        for m1 in (0, 1):
            proj = np.kron(dm([1, 0] if m0 == 0 else [0, 1]), dm([1, 0] if m1 == 0 else [0, 1]))
            P = op_on(proj, [1, 2], N)
            post = P @ rho @ P
            p = float(np.real(np.trace(post)))
            rho_ab = partial_trace_keep(post, [0, 3], N) / p if p > 1e-15 else np.zeros((4, 4), complex)
            r0, r1 = m0 ^ meas_flip[0], m1 ^ meas_flip[1]
            if apply_correction:
                C = correction_map(r0, r1) if correction_map else correction_for(r0, r1)
                CB = np.kron(I2, C)
                rho_ab = CB @ rho_ab @ CB.conj().T
            out.append(BranchResult(f"{m0}{m1}", p, rho_ab))
    return out


def averaged_output(branches: list[BranchResult]) -> np.ndarray:
    return sum(b.probability * b.rho_ab for b in branches)


def ab_before_swap(rho: np.ndarray) -> np.ndarray:
    """Reduced state of (A, B) before any operation on R: should be a product state."""
    return partial_trace_keep(rho, [0, 3], N)


def noisy_swap_average(rho_ar: np.ndarray, rho_rb: np.ndarray, gate_fid: float = 1.0,
                       meas_fid: float = 1.0) -> np.ndarray:
    """Average corrected AB state for a BSM with two-qubit depolarizing gate noise on (R1, R2)
    with probability (1 - gate_fid) and independent outcome bit flips with probability (1 - meas_fid).

    This is the circuit-level noise model that the analytical BDS formula in SeQUeNCe
    (``EntanglementSwappingA_BDS.swapping_res``) is meant to describe; it is used to cross-check it.
    """
    rho = initial_state(rho_ar, rho_rb)
    rho = depolarize_two(rho, 1 - gate_fid, [1, 2], N)
    q = 1 - meas_fid
    total = np.zeros((4, 4), dtype=complex)
    for f0, w0 in ((0, 1 - q), (1, q)):
        for f1, w1 in ((0, 1 - q), (1, q)):
            if w0 * w1 == 0:
                continue
            total = total + w0 * w1 * averaged_output(circuit_bsm(rho, meas_flip=(f0, f1)))
    return total


def werner_swap_fidelity(f1: float, f2: float) -> float:
    """Closed form for swapping two Werner states: F = F1 F2 + (1-F1)(1-F2)/3."""
    return f1 * f2 + (1 - f1) * (1 - f2) / 3


__all__ = ["initial_state", "bell_projection", "circuit_bsm", "averaged_output", "ab_before_swap",
           "noisy_swap_average", "werner_swap_fidelity", "correction_for", "KET"]
