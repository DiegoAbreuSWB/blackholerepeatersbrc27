"""Audit A4/F1: photonic Barrett-Kok + memory decoherence on a single link.

A freshly heralded pair delivered at 1 hop must have F ~ raw_fidelity regardless of how long the memory
sat idle before the attempt started. Compares photonic vs fast with the realistic profile (T_coh 0.1 s)
and two request spacings (slot 2 ms, 100 ms), memory efficiency raised to 0.5 to keep runs short.
"""
import networkx as nx
import pandas as pd

from qra.experiments.sequence_net import RunSpec, run_sequence
from qra.physical.params import load_profile

hw0 = load_profile("configs/realistic.yaml").with_(memory_efficiency=0.5)
rows = []
for gm in ("photonic", "fast"):
    for slot in (2 * 10**9, 100 * 10**9):
        ctrl, _ = run_sequence(RunSpec(nx.path_graph(2), hw0.with_(generation_model=gm), [(0, 1)] * 5, seed=3,
                                       swap_failure_budget=None, window_ps=10**10, slot_ps=slot))
        df = pd.DataFrame(ctrl.results())
        rows.append(dict(model=gm, slot_ms=slot / 1e9, F_per_request=[round(x, 4) for x in df.del_F_phi_plus]))
        print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv("results/audit/physics/f1_stale_timestamp.csv", index=False)
