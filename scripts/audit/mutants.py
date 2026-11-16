"""Audit A3: reversible mutation plugin for pytest (monkeypatches only; no file is edited).

Activated with `-p mutants` and the environment variable QRA_MUTANT=<name>. Each mutant injects one
deliberate defect; a good test suite must FAIL ("kill the mutant"). See scripts/audit/run_mutants.py.
"""
from __future__ import annotations

import os

import numpy as np


def _circuit(n, ops):
    from sequence.components.circuit import Circuit
    c = Circuit(n)
    for op, *q in ops:
        getattr(c, op)(*q)
    return c


def m_corr_swap_xz():
    """Pauli-frame correction convention swapped on the end node: outcome [1,0] gets X, [0,1] gets Z."""
    from sequence.entanglement_management.swapping.swapping_circuit import EntanglementSwappingB_Circuit as B
    B.x_cir, B.z_cir = B.z_cir, B.x_cir


def m_corr_none():
    """No Pauli correction at all on the end node."""
    from sequence.entanglement_management.swapping.swapping_circuit import EntanglementSwappingB_Circuit as B
    B.x_cir = B.z_cir = B.x_z_cir = _circuit(1, [])


def m_corr_drop_z():
    """Only the X part of the correction is applied (Z dropped)."""
    from sequence.entanglement_management.swapping.swapping_circuit import EntanglementSwappingB_Circuit as B
    B.z_cir = _circuit(1, [])
    B.x_z_cir = _circuit(1, [("x", 0)])


def m_bsm_no_h():
    """BSM circuit without the Hadamard: CNOT then measure (projects on the wrong basis)."""
    from sequence.entanglement_management.swapping.swapping_circuit import EntanglementSwappingA_Circuit as A
    A.circuit = _circuit(2, [("cx", 0, 1), ("measure", 0), ("measure", 1)])


def m_bsm_no_cnot():
    """BSM circuit without the CNOT."""
    from sequence.entanglement_management.swapping.swapping_circuit import EntanglementSwappingA_Circuit as A
    A.circuit = _circuit(2, [("h", 0), ("measure", 0), ("measure", 1)])


def m_oracle_corr_swap():
    """The independent oracle's correction convention swapped (X^m0 Z^m1)."""
    import qra.quantum.oracle as o
    X, Z, I2 = o.X, o.Z, o.I2

    def correction_for(m0, m1):
        U = I2
        if m1:
            U = Z @ U
        if m0:
            U = X @ U
        return U
    o.correction_for = correction_for


def m_corr_and_oracle_swap():
    """Shared-assumption mutant: SeQUeNCe AND oracle corrections swapped consistently."""
    m_corr_swap_xz()
    m_oracle_corr_swap()


def m_decohere_noop():
    """Memory decoherence silently disabled."""
    from qra.physical.noise import NoiseModel
    NoiseModel.decohere = lambda self, memory, now_ps: None


def m_decohere_time_unit():
    """Elapsed time converted with the wrong unit (ps treated as ns: 1000x stronger decoherence)."""
    import qra.physical.noise as nz
    orig = nz.pauli_idle_probs
    nz.pauli_idle_probs = lambda t, T, errors: orig(t * 1e3, T, errors)


def m_gate_noise_off():
    """BSM gate depolarizing noise silently disabled."""
    import qra.quantum.protocols as p
    p.apply_two_qubit_depolarizing = lambda qm, keys, p_err: None


def m_fastbk_p_eta():
    """Fast Barrett-Kok success probability eta instead of eta^2/2."""
    import qra.quantum.fast_generation as fg

    def bk(eta):
        p_s = eta
        p_r2 = (1 - eta) / 2
        return p_s, p_r2, 1 - p_s - p_r2
    fg.bk_attempt_probs = bk


def m_atten_units():
    """Fibre attenuation unit error: value interpreted as dB/km where dB/m is expected (x1000)."""
    from sequence.components.optical_channel import QuantumChannel
    orig = QuantumChannel.__init__

    def init(self, name, timeline, attenuation, distance, *a, **k):
        orig(self, name, timeline, attenuation * 1e3, distance, *a, **k)
    QuantumChannel.__init__ = init


def m_attack_elig_always():
    """Attack eligibility ignores the target condition (sabotages every swap of the attacker)."""
    from qra.attacks.qbha import QBHAPolicy
    QBHAPolicy.eligible = lambda self, proto: True


def m_attack_intensity_ignored():
    """Attack intensity ignored (every eligible swap sabotaged)."""
    from qra.attacks.qbha import QBHAPolicy
    orig = QBHAPolicy.decide

    def decide(self, proto):
        saved = self.intensity
        self.intensity = 1.0
        try:
            return orig(self, proto)
        finally:
            self.intensity = saved
    QBHAPolicy.decide = decide


def m_metric_assume_perfect():
    """Delivered-pair metrics read an ideal Phi+ instead of the true joint state."""
    import qra.experiments.sequence_net as sn
    from qra.quantum.bell import bell_dm
    sn.pair_density = lambda tl, m1, m2: bell_dm("phi+")


def m_level_a_pnet():
    """Original model: honest per-node factor changed from 0.8 to 0.9."""
    import qra.experiments.level_a as la
    orig = la.OriginalModel.__init__

    def init(self, *a, **k):
        orig(self, *a, **k)
        self.p_net = 0.9
    la.OriginalModel.__init__ = init


MUTANTS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("m_") and callable(v)}


def pytest_configure(config):
    name = os.environ.get("QRA_MUTANT", "")
    if name:
        MUTANTS[name]()
        config._qra_mutant = name


def pytest_report_header(config):
    return f"QRA_MUTANT={os.environ.get('QRA_MUTANT', '') or '(none)'}"
