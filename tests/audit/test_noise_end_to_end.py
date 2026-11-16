"""Audit A3/A4 — BSM noise is actually applied on the protocol path (closes the surviving mutant
`gate_noise_off` of scripts/audit/mutants.py).

A—R—B, perfect elementary pairs (raw fidelity 1), no memory decoherence:
* gate depolarizing p = 1 - F_g on the two BSM qubits => delivered F(Phi+) = F_g + (1 - F_g)/4 exactly,
  identical for every delivery (ensemble channel);
* readout flips with p = 1 - F_m per bit => each delivery is Phi+ or a wrong Pauli frame (trajectory),
  mean F(Phi+) = F_m^2 (documented mixing of ensemble and trajectory noise, audit finding).
"""
import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import HardwareProfile


def deliveries(hw, n, seed=7):
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(3), hw, [(0, 2)] * n, seed=seed, swap_failure_budget=None,
                                   window_ps=10**10, slot_ps=10**10))
    df = pd.DataFrame(ctrl.results())
    assert (df.outcome == "SUCCESS").all()
    return df.del_F_phi_plus.to_numpy()


def test_gate_noise_applied_on_protocol_path():
    f = deliveries(HardwareProfile(raw_fidelity=1.0, gate_fidelity=0.9, memory_efficiency=0.9), 6)
    assert np.allclose(f, 0.9 + 0.1 / 4, atol=1e-9)


def test_readout_noise_is_a_trajectory_with_mean_fm_squared():
    f = deliveries(HardwareProfile(raw_fidelity=1.0, meas_fidelity=0.8, memory_efficiency=0.9), 200)
    assert set(np.round(f, 9)) <= {0.0, 1.0}
    assert f.mean() == pytest.approx(0.64, abs=4 * np.sqrt(0.64 * 0.36 / 200))
