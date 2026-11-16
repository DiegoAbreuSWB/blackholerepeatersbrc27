"""GATE 1 evidence: per-trial A—R—B swapping validation against the independent oracle.

Outputs (results/validation/):
  swapping_validation.csv        one row per trial (controlled + negative + full-stack)
  swapping_trace_fullstack.csv   every traced EG/ES event of the full-stack A—R—B runs
  swapping_validation_summary.json  counts, pass/fail per test family, provenance

Usage: python scripts/validate_swapping.py
"""
from __future__ import annotations

import json
import warnings
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore", category=SyntaxWarning)

from qra.experiments.harness import build_arb, install_swap, prepare_pairs  # noqa: E402
from qra.experiments.sequence_net import RunSpec, run_sequence  # noqa: E402
from qra.metrics.provenance import write_manifest  # noqa: E402
from qra.physical.params import HardwareProfile  # noqa: E402
from qra.quantum import oracle  # noqa: E402
from qra.quantum.bell import summarize, werner  # noqa: E402
from qra.quantum.probe import pair_density  # noqa: E402
from qra.quantum.protocols import use_sequence_protocols  # noqa: E402
from qra.quantum.trace import Tracer  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "results" / "validation"
UNCORR = {"00": "phi+", "01": "psi+", "10": "phi-", "11": "psi-"}
CORR = {"00": "I", "01": "X", "10": "Z", "11": "ZX"}


def controlled(test, seed, rho_ar=None, rho_rb=None, success_prob=1.0, setup=None):
    use_sequence_protocols()
    arb = build_arb(seed)
    prepare_pairs(arb, rho_ar, rho_rb)
    install_swap(arb, success_prob=success_prob)
    if setup:
        setup(arb)
    with Tracer() as tr:
        arb.tl.run()
    es = tr.events("ES_A")[0]
    bs = {r["node"]: r for r in tr.events("ES_B")}
    fin = summarize(pair_density(arb.tl, arb.mem_A, arb.mem_B))
    m = es["meas_res"]
    row = dict(family="controlled", test=test, seed=seed, request_id=None, t_swap_ps=es["t_ps"],
               event_id_swap=es["event_id"], memories=f"{arb.mem_A.name}|{arb.mem_R1.name}|{arb.mem_R2.name}|{arb.mem_B.name}",
               bsm_executed=es["bsm_executed"], swap_success=es["is_success"], meas_res=m,
               correction_on_B=CORR.get(m, ""), pre_left_F=es.get("pre_left_F_phi_plus"),
               pre_right_F=es.get("pre_right_F_phi_plus"), pre_ends_concurrence=es.get("pre_ends_concurrence"),
               post_uncorrected_bell=es.get("post_ends_uncorrected_best_bell"),
               oracle_uncorrected_bell=UNCORR.get(m), t_A_ps=bs.get("A", {}).get("t_ps"),
               t_B_ps=bs.get("B", {}).get("t_ps"), A_accepted=bs.get("A", {}).get("accepted"),
               B_accepted=bs.get("B", {}).get("accepted"), R_memories_reset=es["left_memo_reset"] and es["right_memo_reset"],
               A_points_to_B=arb.mem_A.entangled_memory["node_id"] == "B",
               B_points_to_A=arb.mem_B.entangled_memory["node_id"] == "A",
               **{f"final_{k}": v for k, v in fin.items()})
    return row, arb


def main():
    rows = []
    # --- positive: ideal pairs, 400 trials
    for s in range(400):
        r, _ = controlled("ideal", s)
        r["expected_F"] = 1.0
        r["PASS"] = (r["pre_ends_concurrence"] < 1e-12 and r["post_uncorrected_bell"] == r["oracle_uncorrected_bell"]
                     and abs(r["final_F_phi_plus"] - 1) < 1e-9 and r["R_memories_reset"]
                     and r["A_points_to_B"] and r["B_points_to_A"]
                     and r["t_A_ps"] == r["t_swap_ps"] + 5 * 10**6 and r["t_B_ps"] == r["t_swap_ps"] + 7 * 10**6)
        rows.append(r)
    # --- positive: Werner inputs
    for f1, f2 in [(0.95, 0.9), (0.9, 0.8), (0.8, 0.7), (0.7, 0.6)]:
        for s in range(25):
            r, _ = controlled(f"werner_{f1}_{f2}", s, werner(f1), werner(f2))
            r["expected_F"] = oracle.werner_swap_fidelity(f1, f2)
            r["PASS"] = abs(r["final_F_phi_plus"] - r["expected_F"]) < 1e-9
            rows.append(r)
    # --- positive: arbitrary mixed inputs compared matrix-wise with the oracle branch
    for s in range(100):
        rng = np.random.default_rng(10_000 + s)
        mats = []
        for _ in range(2):
            G = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
            rho = G @ G.conj().T
            mats.append(rho / np.trace(rho))
        r, arb = controlled("random_mixed", s, *mats)
        br = {b.label: b for b in oracle.circuit_bsm(oracle.initial_state(*mats))}[r["meas_res"]]
        diff = float(np.max(np.abs(pair_density(arb.tl, arb.mem_A, arb.mem_B) - br.rho_ab)))
        r["max_abs_diff_vs_oracle"] = diff
        r["oracle_branch_probability"] = br.probability
        r["PASS"] = diff < 1e-9
        rows.append(r)
    # --- negative controls
    for s in range(20):
        r, _ = controlled("neg_swap_disabled", s, success_prob=0.0)
        r["PASS"] = (not r["swap_success"]) and not r["bsm_executed"] and r["final_concurrence"] < 1e-12 \
            and not r["A_accepted"] and not r["B_accepted"]
        rows.append(r)

    def expire_setup(arb):
        for m in (arb.mem_R1, arb.mem_R2):
            m.coherence_time = 2e-6
            m._schedule_expiration()
    for s in range(20):
        r, _ = controlled("neg_memory_expired", s, setup=expire_setup)
        r["PASS"] = r["swap_success"] and not r["A_accepted"] and not r["B_accepted"] \
            and not r["A_points_to_B"] and not r["B_points_to_A"]
        rows.append(r)

    def lose_msg(arb):
        from sequence.kernel.event import Event
        from sequence.kernel.process import Process
        arb.tl.schedule(Event(arb.t_swap + 1, Process(arb.B, "set_down", [True])))
    for s in range(20):
        r, _ = controlled("neg_result_lost_at_B", s, setup=lose_msg)
        # A claims B, B does not claim A: a two-sided success criterion must not count it
        r["PASS"] = r["A_points_to_B"] and not r["B_points_to_A"] and r["B_accepted"] is None
        r["F_phi_plus_without_B_correction"] = r["final_F_phi_plus"]
        rows.append(r)

    # --- full stack A—R—B
    use_sequence_protocols()
    ctrl, tr = run_sequence(RunSpec(nx.path_graph(3), HardwareProfile(), [(0, 2), (2, 0)] * 25, seed=11,
                                    swap_failure_budget=None), trace=True)
    tdf = tr.dataframe()
    for st in ctrl.results():
        ev = tdf[tdf.request_id == st["rid"]]
        es = ev[ev.event == "ES_A"]
        eg = ev[ev.event == "EG_SUCCESS"]
        esb = ev[ev.event == "ES_B"]
        t_es = int(es.t_ps.iloc[0]) if len(es) else None
        rows.append(dict(family="full_stack", test="full_stack_ideal", seed=11, request_id=st["rid"],
                         t_swap_ps=t_es, event_id_swap=int(es.event_id.iloc[0]) if len(es) else None,
                         swap_success=bool(es.is_success.iloc[0]) if len(es) else None,
                         meas_res=es.meas_res.iloc[0] if len(es) else None,
                         correction_on_B=CORR.get(es.meas_res.iloc[0]) if len(es) else None,
                         pre_ends_concurrence=float(es.pre_ends_concurrence.iloc[0]) if len(es) else None,
                         post_uncorrected_bell=es.post_ends_uncorrected_best_bell.iloc[0] if len(es) else None,
                         oracle_uncorrected_bell=UNCORR.get(es.meas_res.iloc[0]) if len(es) else None,
                         t_last_EG_ps=int(eg.t_ps.max()), n_EG_success_events=len(eg),
                         t_A_ps=int(esb.t_ps.min()), t_B_ps=int(esb.t_ps.max()), outcome=st["outcome"],
                         route=st["route"], latency_ps=st["latency_ps"],
                         final_F_phi_plus=st.get("del_F_phi_plus"), final_concurrence=st.get("del_concurrence"),
                         final_negativity=st.get("del_negativity"), final_best_bell=st.get("del_best_bell"),
                         PASS=(st["outcome"] == "SUCCESS" and abs(st["del_F_phi_plus"] - 1) < 1e-9
                               and len(es) == 1 and int(eg.t_ps.max()) <= t_es
                               and float(es.pre_ends_concurrence.iloc[0]) < 1e-12
                               and es.post_ends_uncorrected_best_bell.iloc[0] == UNCORR[es.meas_res.iloc[0]]
                               and st["t_done"] == int(esb.t_ps.max()))))
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "swapping_validation.csv", index=False)
    tdf.to_csv(OUT / "swapping_trace_fullstack.csv", index=False)
    summary = df.groupby("test").PASS.agg(["count", "sum"]).rename(columns={"sum": "passed"})
    summary["all_pass"] = summary["count"] == summary["passed"]
    outcomes = df[df.test == "ideal"].meas_res.value_counts().to_dict()
    result = {"gate": "GATE 1", "verdict": "PASS" if bool(summary.all_pass.all()) else "FAIL",
              "per_test": summary.reset_index().to_dict(orient="records"),
              "ideal_outcome_counts": outcomes}
    write_manifest(OUT / "swapping_validation_summary.json", result)
    print(json.dumps(result, indent=1, default=str))


if __name__ == "__main__":
    main()
