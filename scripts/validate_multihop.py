"""GATE 2 evidence: chained swapping over 2-5 links in the full SeQUeNCe stack.

Outputs:
  results/validation/multihop_validation.csv   per request (links, F0, outcome, fidelity vs closed form, latency, pairs)
  results/validation/multihop_trace_4links.csv chronological event trace of one 4-link request
  results/figures/multihop_timeline.png        event diagram (time x node)
  results/validation/multihop_summary.json     summary + provenance
"""
from __future__ import annotations

import json
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import networkx as nx  # noqa: E402
import pandas as pd  # noqa: E402

warnings.filterwarnings("ignore", category=SyntaxWarning)

from qra.experiments.sequence_net import RunSpec, run_sequence  # noqa: E402
from qra.metrics.provenance import write_manifest  # noqa: E402
from qra.physical.params import HardwareProfile  # noqa: E402
from qra.quantum.oracle import werner_swap_fidelity  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def chain_f(f0, links):
    f = f0
    for _ in range(links - 1):
        f = werner_swap_fidelity(f, f0)
    return f


def main():
    rows = []
    for links in (2, 3, 4, 5):
        for f0 in (1.0, 0.95, 0.9):
            ctrl, _ = run_sequence(RunSpec(nx.path_graph(links + 1), HardwareProfile(raw_fidelity=f0),
                                           [(0, links)] * 30, seed=100 + links, swap_failure_budget=None))
            for st in ctrl.results():
                rows.append(dict(links=links, F0=f0, rid=st["rid"], outcome=st["outcome"],
                                 F_state=st.get("del_F_phi_plus"), F_closed_form=chain_f(f0, links),
                                 F_label=st.get("del_label_fidelity"), concurrence=st.get("del_concurrence"),
                                 latency_us=st["latency_ps"] / 1e6 if st["latency_ps"] else None,
                                 eg_success=st["eg_success"], pairs_wasted=st["pairs_wasted"], swaps=st["swaps"]))
    df = pd.DataFrame(rows)
    df["abs_err"] = (df.F_state - df.F_closed_form).abs()
    out = ROOT / "results" / "validation"
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "multihop_validation.csv", index=False)

    # one traced 4-link request for the chronological diagram
    ctrl, tr = run_sequence(RunSpec(nx.path_graph(5), HardwareProfile(), [(0, 4)], seed=3,
                                    swap_failure_budget=None), trace=True)
    t = tr.dataframe()
    t = t[t.event.isin(["EG_SUCCESS", "ES_A", "ES_B"])].copy()
    t["t_us"] = (t.t_ps - ctrl.results()[0]["t_start"]) / 1e6
    keep = ["event_id", "t_us", "event", "node", "memory", "remote_node", "left_node", "right_node", "meas_res",
            "msg_meas_res", "accepted", "pair_F_phi_plus", "pre_ends_concurrence", "post_ends_uncorrected_best_bell",
            "post_F_phi_plus"]
    t[[c for c in keep if c in t]].to_csv(out / "multihop_trace_4links.csv", index=False)
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ymap = {f"n{i}": i for i in range(5)}
    style = {"EG_SUCCESS": ("o", "#4C78A8", "elementary pair heralded"),
             "ES_A": ("s", "#E45756", "swap (BSM) at repeater"),
             "ES_B": ("^", "#54A24B", "swap result received")}
    for ev, (mk, col, lab) in style.items():
        sub = t[t.event == ev]
        ax.scatter(sub.t_us, sub.node.map(ymap), marker=mk, color=col, label=lab, zorder=3)
    for _, e in t[t.event == "ES_B"].iterrows():
        a = t[(t.event == "ES_A") & (t.node == e.src) & (t.t_us <= e.t_us)].iloc[-1]
        ax.annotate("", xy=(e.t_us, ymap[e.node]), xytext=(a.t_us, ymap[a.node]),
                    arrowprops=dict(arrowstyle="->", color="#999999", lw=0.8))
    ax.set_yticks(range(5), ["A (n0)", "R1 (n1)", "R2 (n2)", "R3 (n3)", "B (n4)"])
    ax.set_xlabel("time since reservation start (µs)")
    ax.set_title("A—R1—R2—R3—B: nested swapping in SeQUeNCe (ideal, 1 km links)")
    ax.legend(loc="lower right", fontsize=8, frameon=False)
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    figdir = ROOT / "results" / "figures"
    figdir.mkdir(parents=True, exist_ok=True)
    fig.savefig(figdir / "multihop_timeline.png", dpi=150)

    summ = df.groupby(["links", "F0"]).agg(n=("rid", "size"), success=("outcome", lambda s: (s == "SUCCESS").mean()),
                                           F_state=("F_state", "mean"), F_closed=("F_closed_form", "first"),
                                           max_err=("abs_err", "max"), F_label=("F_label", "mean"),
                                           latency_us=("latency_us", "mean"), eg=("eg_success", "mean"),
                                           wasted=("pairs_wasted", "mean")).reset_index()
    verdict = bool((summ.success == 1).all() and (summ.max_err < 1e-9).all()
                   and summ.groupby("F0").latency_us.apply(lambda s: s.is_monotonic_increasing).all())
    res = {"gate": "GATE 2", "verdict": "PASS" if verdict else "FAIL", "summary": summ.to_dict(orient="records")}
    write_manifest(out / "multihop_summary.json", res)
    print(summ.round(4).to_string())
    print(res["verdict"])


if __name__ == "__main__":
    main()
