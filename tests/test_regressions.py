"""Regression tests for defects found by the independent audit (docs/audit/08_findings_matrix.md)."""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.experiments.sequence_net import RunSpec, is_useful, run_sequence
from qra.physical.params import HardwareProfile, load_profile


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


# ---------------------------------------------------------------------------------------------
# M1 — "useful" must exclude F = 0.5 (reachable by separable states)
# ---------------------------------------------------------------------------------------------
def test_useful_threshold_is_strict():
    assert not is_useful(0.5, 0.5)
    assert not is_useful(0.49999999999999994, 0.5)
    assert not is_useful(0.5 + 1e-12, 0.5)
    assert is_useful(0.5 + 1e-6, 0.5)
    assert is_useful(0.92, 0.5)


def test_wrong_basis_attack_deliveries_are_never_useful():
    pol = {1: dict(variant="operation", report_success=True, targets=frozenset({"n0"}), seed=1)}
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(3), HardwareProfile(), [(0, 2)] * 6, seed=2, policies=pol))
    df = pd.DataFrame(ctrl.results())
    ok = df[df.outcome == "SUCCESS"]
    assert len(ok) > 0 and (ok.del_F_phi_plus <= 0.5 + 1e-9).all() and (ok.above_threshold == 0).all()


# ---------------------------------------------------------------------------------------------
# F13 — t_coherence_s=None (no decoherence) crashed run_sequence
# ---------------------------------------------------------------------------------------------
def test_coherence_time_none_means_no_decoherence():
    hw = HardwareProfile(raw_fidelity=0.95, generation_model="fast", t_coherence_s=None)
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(3), hw, [(0, 2)] * 3, seed=1, swap_failure_budget=None))
    df = pd.DataFrame(ctrl.results())
    assert (df.outcome == "SUCCESS").all()
    assert np.allclose(df.del_F_phi_plus, 0.95 * 0.95 + 0.05 * 0.05 / 3, atol=1e-9)
