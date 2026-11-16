"""Two-qubit state analysis utilities (independent of SeQUeNCe).

Conventions: computational basis |q0 q1>, q0 is the most significant bit.
All functions accept density matrices (4x4) unless stated otherwise.
"""
from __future__ import annotations

import numpy as np

SQ = 1 / np.sqrt(2)

KET = {
    "phi+": np.array([SQ, 0, 0, SQ], dtype=complex),
    "phi-": np.array([SQ, 0, 0, -SQ], dtype=complex),
    "psi+": np.array([0, SQ, SQ, 0], dtype=complex),
    "psi-": np.array([0, SQ, -SQ, 0], dtype=complex),
}
BELL_ORDER = ("phi+", "phi-", "psi+", "psi-")

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) * SQ
PAULI = {"I": I2, "X": X, "Y": Y, "Z": Z}


def dm(ket: np.ndarray) -> np.ndarray:
    ket = np.asarray(ket, dtype=complex).reshape(-1)
    return np.outer(ket, ket.conj())


def bell_dm(name: str) -> np.ndarray:
    return dm(KET[name])


def werner(fidelity: float, target: str = "phi+") -> np.ndarray:
    """Werner state: F |B><B| + (1-F)/3 (sum of the other three Bell projectors)."""
    rho = fidelity * bell_dm(target)
    for name in BELL_ORDER:
        if name != target:
            rho = rho + (1 - fidelity) / 3 * bell_dm(name)
    return rho


def bell_fidelities(rho: np.ndarray) -> dict[str, float]:
    """<B|rho|B> for the four Bell states."""
    rho = np.asarray(rho, dtype=complex)
    return {n: float(np.real(KET[n].conj() @ rho @ KET[n])) for n in BELL_ORDER}


def best_bell(rho: np.ndarray) -> tuple[str, float]:
    f = bell_fidelities(rho)
    name = max(f, key=f.get)
    return name, f[name]


def concurrence(rho: np.ndarray) -> float:
    """Wootters concurrence of a two-qubit density matrix."""
    rho = np.asarray(rho, dtype=complex)
    yy = np.kron(Y, Y)
    rho_tilde = yy @ rho.conj() @ yy
    evals = np.linalg.eigvals(rho @ rho_tilde)
    lam = np.sqrt(np.clip(np.sort(np.real(evals))[::-1], 0, None))
    return float(max(0.0, lam[0] - lam[1] - lam[2] - lam[3]))


def partial_transpose(rho: np.ndarray, subsystem: int = 1) -> np.ndarray:
    r = np.asarray(rho, dtype=complex).reshape(2, 2, 2, 2)  # (a, b, a', b')
    if subsystem == 1:
        r = r.transpose(0, 3, 2, 1)
    else:
        r = r.transpose(2, 1, 0, 3)
    return r.reshape(4, 4)


def negativity(rho: np.ndarray) -> float:
    """N(rho) = (||rho^{T_B}||_1 - 1)/2 = |sum of negative eigenvalues of rho^{T_B}|."""
    ev = np.linalg.eigvalsh(partial_transpose(rho))
    return float(-np.sum(ev[ev < 0]))


def is_valid_density(rho: np.ndarray, tol: float = 1e-9) -> bool:
    rho = np.asarray(rho, dtype=complex)
    herm = np.allclose(rho, rho.conj().T, atol=tol)
    tr = abs(np.trace(rho) - 1) < 1e-7
    psd = np.min(np.linalg.eigvalsh((rho + rho.conj().T) / 2)) > -1e-9
    return bool(herm and tr and psd)


def summarize(rho: np.ndarray) -> dict[str, float | str]:
    f = bell_fidelities(rho)
    name, fmax = best_bell(rho)
    return {
        "F_phi_plus": f["phi+"],
        "F_phi_minus": f["phi-"],
        "F_psi_plus": f["psi+"],
        "F_psi_minus": f["psi-"],
        "best_bell": name,
        "F_best": fmax,
        "concurrence": concurrence(rho),
        "negativity": negativity(rho),
    }


# ---------------------------------------------------------------------------
# Generic n-qubit helpers
# ---------------------------------------------------------------------------

def op_on(op: np.ndarray, targets: list[int], n: int) -> np.ndarray:
    """Embed a k-qubit operator acting on qubits `targets` (in that order) into n qubits."""
    k = len(targets)
    op = np.asarray(op, dtype=complex).reshape([2] * (2 * k))
    full = np.eye(2 ** n, dtype=complex).reshape([2] * (2 * n))
    # apply op to the "output" indices of identity
    in_axes = list(range(k, 2 * k))
    out_axes = targets
    res = np.tensordot(op, full, axes=(in_axes, out_axes))
    # res axes: op outputs (k) + remaining full axes (2n - k), with targets removed
    remaining = [i for i in range(2 * n) if i not in targets]
    order = [None] * (2 * n)
    for j, t in enumerate(targets):
        order[t] = j
    for j, r in enumerate(remaining):
        order[r] = k + j
    res = res.transpose(order)
    return res.reshape(2 ** n, 2 ** n)


def partial_trace_keep(rho: np.ndarray, keep: list[int], n: int) -> np.ndarray:
    """Reduced density matrix of qubits `keep` (returned in the order given by `keep`)."""
    r = np.asarray(rho, dtype=complex).reshape([2] * (2 * n))
    traced = [i for i in range(n) if i not in keep]
    # trace out from highest to lowest so indices stay valid
    cur_n = n
    labels = list(range(n))
    for q in sorted(traced, reverse=True):
        idx = labels.index(q)
        r = np.trace(r, axis1=idx, axis2=idx + cur_n)
        labels.pop(idx)
        cur_n -= 1
    # reorder to `keep` order
    perm = [labels.index(q) for q in keep]
    r = r.transpose(perm + [p + cur_n for p in perm])
    d = 2 ** len(keep)
    return r.reshape(d, d)


def pauli_channel(rho: np.ndarray, probs: dict[str, float], target: int, n: int) -> np.ndarray:
    """rho -> sum_k p_k P_k rho P_k on qubit `target` of an n-qubit state."""
    out = np.zeros_like(rho, dtype=complex)
    for name, p in probs.items():
        if p == 0:
            continue
        U = op_on(PAULI[name], [target], n)
        out = out + p * (U @ rho @ U.conj().T)
    return out


def depolarize_two(rho: np.ndarray, p: float, targets: list[int], n: int) -> np.ndarray:
    """Two-qubit depolarizing channel on `targets`: (1-p) rho + p * (I/4 ⊗ Tr_targets rho)."""
    if p == 0:
        return rho
    # uniform two-qubit Pauli twirl: (1/16) sum_P P rho P = I/4 ⊗ Tr_targets(rho)
    acc = np.zeros_like(rho, dtype=complex)
    for a in "IXYZ":
        for b in "IXYZ":
            U = op_on(np.kron(PAULI[a], PAULI[b]), targets, n)
            acc = acc + U @ rho @ U.conj().T
    return (1 - p) * rho + p * acc / 16
