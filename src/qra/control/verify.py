"""Verification pairs (network tomography samples) of the closed loop.

Designation. Before a request is issued its source decides, with a generator that only the endpoints and the
controller hold (stream ``verify`` of the scenario, independent of the attacker and of the physics), whether the
pair it will receive is a *verification pair* (probability ``budget``) and in which basis it will be measured
(uniform over XX, YY, ZZ). The decision travels to the far endpoint inside the authenticated, encrypted
endpoint-to-endpoint signalling; repeaters never see it. All draws are made per request index up front, so
paired arms (same seed) designate the same requests and bases whatever routes the controller installs.

Measurement. When both endpoints hold the delivered pair (the instant the request is delivered), each endpoint
measures its qubit once in the designated basis and the pair is consumed: it is never also counted as a pair
available to the application. The joint outcome (m_src, m_dst) is sampled from the delivered two-qubit density
matrix (the simulator's state, read only to *sample* the measurement; the controller receives only the two
bits), with one uniform number of the ``verify`` stream per pair.

Pauli frame. SeQUeNCe's swapping protocol applies the X/Z corrections at the far endpoint before the pair is
declared entangled, so the reference state is |Phi+> and the expected eigenvalues are <XX> = +1, <YY> = -1,
<ZZ> = +1. Bit m = 0 is eigenvalue +1. Parity = (-1)^(m_src xor m_dst); it ``agrees`` when it equals the sign of
the basis. A parity exists only once both MEAS_RESULT messages have reached the controller.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

BASES = ("XX", "YY", "ZZ")
SIGN = {"XX": 1, "YY": -1, "ZZ": 1}
_SQ = 1 / np.sqrt(2)
_H = np.array([[1, 1], [1, -1]], dtype=complex) * _SQ
_SDG = np.array([[1, 0], [0, -1j]], dtype=complex)
# single-qubit rotation that maps the eigenbasis of the Pauli operator to the computational basis (+1 -> |0>)
ROTATION = {"X": _H, "Y": _H @ _SDG, "Z": np.eye(2, dtype=complex)}


def outcome_probs(rho: np.ndarray, basis: str) -> np.ndarray:
    """P(m_src, m_dst) for (00, 01, 10, 11) when both qubits of ``rho`` (order src, dst) are measured in ``basis``."""
    u1 = ROTATION[basis[0]]
    u2 = ROTATION[basis[1]]
    u = np.kron(u1, u2)
    p = np.real(np.diag(u @ np.asarray(rho, dtype=complex) @ u.conj().T))
    p = np.clip(p, 0.0, None)
    return p / p.sum()


def correlator(rho: np.ndarray, basis: str) -> float:
    """<P x P> of ``rho`` from :func:`outcome_probs` (P the basis' Pauli operator)."""
    p = outcome_probs(rho, basis)
    return float(p[0] - p[1] - p[2] + p[3])


def sample_bits(rho: np.ndarray, basis: str, u: float) -> tuple[int, int]:
    """Joint outcome (m_src, m_dst) by inverse CDF with the uniform ``u``."""
    cdf = np.cumsum(outcome_probs(rho, basis))
    k = int(np.searchsorted(cdf, u, side="right"))
    k = min(k, 3)
    return k >> 1, k & 1


def parity(m_src: int, m_dst: int) -> int:
    return -1 if (int(m_src) ^ int(m_dst)) else 1


def agrees(basis: str, m_src: int, m_dst: int) -> int:
    return int(parity(m_src, m_dst) == SIGN[basis])


@dataclass
class VerificationPlan:
    """Per-request designation, basis and measurement uniform, drawn up front from the ``verify`` stream."""
    designated: np.ndarray     # bool per request index
    basis: np.ndarray          # index into BASES per request
    u_meas: np.ndarray         # uniform per request (used only if the pair is delivered and designated)
    budget: float

    @classmethod
    def draw(cls, n_requests: int, budget: float, seed: int) -> "VerificationPlan":
        if not 0.0 <= budget <= 1.0:
            raise ValueError(f"verification budget must be in [0, 1], got {budget}")
        rng = np.random.default_rng(seed)
        u = rng.random(n_requests)
        b = rng.integers(0, 3, size=n_requests)
        m = rng.random(n_requests)
        return cls(u < budget, b, m, float(budget))

    def is_designated(self, rid: int) -> bool:
        return bool(self.designated[rid])

    def basis_of(self, rid: int) -> str:
        return BASES[int(self.basis[rid])]
