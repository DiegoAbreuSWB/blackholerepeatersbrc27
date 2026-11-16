"""Regression tests for defects found by the independent audit (docs/audit/08_findings_matrix.md)."""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import load_profile


# ---------------------------------------------------------------------------------------------
# F1 — photonic Barrett-Kok + memory decoherence used the previous pair's timestamp
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("slot_ps", [2 * 10**9, 100 * 10**9])
def test_photonic_fidelity_does_not_depend_on_request_spacing(slot_ps):
    hw = load_profile("configs/realistic.yaml").with_(memory_efficiency=0.5, generation_model="photonic")
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(2), hw, [(0, 1)] * 4, seed=3, swap_failure_budget=None,
                                   window_ps=10**10, slot_ps=slot_ps))
    f = pd.DataFrame(ctrl.results()).del_F_phi_plus.to_numpy()
    # a freshly heralded 1-hop pair is delivered microseconds after the click: F ~ raw fidelity, every request
    assert np.allclose(f, hw.raw_fidelity, atol=2e-3), f


def test_photonic_and_fast_agree_under_decoherence():
    base = load_profile("configs/realistic.yaml").with_(memory_efficiency=0.5)
    out = {}
    for gm in ("photonic", "fast"):
        ctrl, _ = run_sequence(RunSpec(nx.path_graph(2), base.with_(generation_model=gm), [(0, 1)] * 4, seed=5,
                                       swap_failure_budget=None, window_ps=10**10, slot_ps=50 * 10**9))
        out[gm] = pd.DataFrame(ctrl.results()).del_F_phi_plus.to_numpy()
    assert np.allclose(out["photonic"], out["fast"], atol=2e-3)
