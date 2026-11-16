"""Read quantum states out of SeQUeNCe's density-matrix quantum manager.

These helpers *only read* simulator state. They are used for validation (ground truth); they must
never be used as if they were measurements available to a network operator (see monitoring/).
"""
from __future__ import annotations

import numpy as np

from .bell import partial_trace_keep


def joint_density(qm, keys: list[int]) -> np.ndarray:
    """Density matrix of the qubits `keys` (in that order), tracing out everything else.

    Works whether the keys live in one joint state or in several product factors.
    """
    groups: list[tuple[list[int], np.ndarray]] = []
    seen: set[int] = set()
    for k in keys:
        if k in seen:
            continue
        st = qm.get(k)
        st_keys = list(st.keys)
        rho = np.asarray(st.state, dtype=complex)
        if rho.ndim == 1:  # ket formalism fallback
            rho = np.outer(rho, rho.conj())
        groups.append((st_keys, rho))
        seen.update(st_keys)
    all_keys: list[int] = []
    full = np.ones((1, 1), dtype=complex)
    for st_keys, rho in groups:
        all_keys += st_keys
        full = np.kron(full, rho)
    keep = [all_keys.index(k) for k in keys]
    return partial_trace_keep(full, keep, len(all_keys))


def pair_density(timeline, mem_a, mem_b) -> np.ndarray:
    """Two-qubit density matrix of two SeQUeNCe Memory objects (order: mem_a, mem_b)."""
    return joint_density(timeline.quantum_manager, [mem_a.qstate_key, mem_b.qstate_key])


def shares_state(timeline, mem_a, mem_b) -> bool:
    qm = timeline.quantum_manager
    return mem_b.qstate_key in qm.get(mem_a.qstate_key).keys
