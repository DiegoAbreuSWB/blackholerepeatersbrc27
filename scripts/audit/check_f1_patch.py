"""Audit: validate the proposed F1 patch (docs/audit/08_findings_matrix.md §2.1) by monkeypatch, src untouched."""
import networkx as nx
import pandas as pd
from sequence.entanglement_management.generation.barret_kok import BarretKokA

import qra.quantum.protocols as P
from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import load_profile


def patched(self):
    ctx = P.ctx_of(self)
    if ctx is not None and ctx.noise is not None:
        self.memory._qra_last_update = getattr(self, "_qra_click_time", self.owner.timeline.now())
    BarretKokA._entanglement_succeed(self)
    if ctx is not None:
        if ctx.noise is not None:
            ctx.noise.decohere(self.memory, self.owner.timeline.now())
        ctx.on_generation(self, True)


P.QraBarretKokA._entanglement_succeed = patched
hw = load_profile("configs/realistic.yaml").with_(memory_efficiency=0.5, generation_model="photonic")
for slot in (2 * 10**9, 100 * 10**9):
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(2), hw, [(0, 1)] * 5, seed=3, swap_failure_budget=None,
                                   window_ps=10**10, slot_ps=slot))
    print("patched photonic slot_ms", slot / 1e9, [round(x, 4) for x in pd.DataFrame(ctrl.results()).del_F_phi_plus])
