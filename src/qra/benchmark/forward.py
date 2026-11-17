"""Forward model of end-to-end observations (docs/benchmark/00_protocol.md §5, QNT).

Integrity. Each component c of a route (elementary link or swapping node) acts as a Pauli channel on the two-qubit
Bell-diagonal state, with Pauli eigenvalues lambda_c = (lambda_X, lambda_Y, lambda_Z) (lambda = 1: noiseless). With
correct Pauli-frame corrections the end-to-end eigenvalues are the products over the components (checked
numerically against exact density matrices: ``tests/test_bench_forward.py``), and on |Phi+> the endpoint
correlators are

    <XX> = lambda_X,   <YY> = -lambda_Y,   <ZZ> = lambda_Z,

so one pair measured once in basis b gives parity s_b with probability (1 + lambda_b) / 2 (s = +1, -1, +1).

* A swap sabotaged by the wrong-basis measurement reported as success (``operation_success``) delivers a pair with
  <XX> = <YY> = 0 and a random-sign ZZ: per measured pair, lambda = 0 in every basis.
* A two-qubit depolarizing channel of probability p before the BSM (benign gate degradation) gives lambda = 1 - p.
* An attack or fault that acts on a fraction q of the swaps of a request class multiplies that class's lambda by
  kappa = 1 - q (q = intensity for the attack, q = p for the gate fault).

Availability. A request with h >= 2 hops fails (FAIL_SWAP or TIMEOUT) with baseline probability p0(h). A component
that makes a fraction delta of the requests of a class fail adds p = p0 + (1 - p0) delta (abort at intensity 1
makes every exposed request fail after the swap-failure budget: delta = 1).

Self-reports. A node reports each of its swaps as failed with baseline probability r0 (1 - p_swap); a fault or
attack adds r = r0 + (1 - r0) delta for the affected class.

Composition holds exactly for Pauli channels; decoherence in storage (nv_phenom_v2: dephasing + depolarizing,
both Pauli) is Pauli but depends on the storage time, which varies per request, so a per-route constant is an
approximation whose error is measured in ``scripts/benchmark/forward_check.py``.
"""
from __future__ import annotations

import numpy as np

BASES = ("XX", "YY", "ZZ")
SIGN = {"XX": 1, "YY": -1, "ZZ": 1}


def route_eigenvalues(components: list[np.ndarray]) -> np.ndarray:
    """End-to-end Pauli eigenvalues (lambda_X, lambda_Y, lambda_Z): product over the route's components."""
    out = np.ones(3)
    for lam in components:
        out = out * np.asarray(lam, float)
    return out


def parity_agree_prob(lam_b: float | np.ndarray) -> np.ndarray:
    """P(measured parity equals the |Phi+> sign of the basis) = (1 + lambda_b) / 2."""
    return (1.0 + np.asarray(lam_b, float)) / 2.0


def pauli_eigenvalues(probs) -> np.ndarray:
    """Pauli eigenvalues of a Pauli channel with probabilities (p_I, p_X, p_Y, p_Z)."""
    pi, px, py, pz = (float(x) for x in probs)
    return np.array([pi + px - py - pz, pi - px + py - pz, pi - px - py + pz])


def depolarizing_eigenvalues(p: float) -> np.ndarray:
    """Two-qubit depolarizing (full twirl) of probability p on the BSM inputs: end pair maximally mixed w.p. p."""
    return np.full(3, 1.0 - p)


def failure_prob(p0: np.ndarray, delta: float | np.ndarray) -> np.ndarray:
    return p0 + (1.0 - p0) * delta
