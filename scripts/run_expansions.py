"""Phase 7 — expansions (run with independent shard processes; resumable).

  python scripts/run_expansions.py run [--workers 6] [--only frac placement intensity physics]
  python scripts/run_expansions.py analyze

Sweeps (paired: same scenarios with/without attack, as in Gate 5):
  frac       attacker fraction 0, 5, 10, 20, 30, 40 %          A_swap (all series, n=48, 200 seeds) + B_crn (3 series, n=48, 20 seeds)
  placement  random / degree / betweenness                     idem
  intensity  25 / 50 / 75 / 100 % of eligible swaps            idem
  physics    Level C, grid n=24, 10 seeds: link length, coherence time, gate/measurement fidelity, memories
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from qra.experiments.replication import SERIES, _task, series_name  # noqa: E402
from qra.metrics.provenance import campaign_manifest_path, write_manifest  # noqa: E402

B_SERIES = [("grid", 0), ("ba", 3), ("er", 0.3)]
N = 48
PHYSICS = {
    "L1": {"link_length_km": 1.0}, "L5": {"link_length_km": 5.0}, "L10": {"link_length_km": 10.0},
    "T0.01": {"t_coherence_s": 0.01, "memory_cutoff_s": 0.01}, "T1": {"t_coherence_s": 1.0, "memory_cutoff_s": 1.0},
    "G0.95": {"gate_fidelity": 0.95, "meas_fidelity": 0.9}, "G0.995": {"gate_fidelity": 0.995, "meas_fidelity": 0.99},
    "M2": {"memo_size": 2}, "base": {},
}


def build(only):
    tasks = []

    def add(exp, level, series, n, seeds, intensity=0.5, frac=0.2, placement="random", overrides=None):
        for topo, param in series:
            for s in seeds:
                tasks.append((exp, level, topo, param, n, s, intensity, "abort", frac, placement, overrides))

    if not only or "frac" in only:
        for f in (0.0, 0.05, 0.1, 0.2, 0.3, 0.4):
            add(f"exp_frac{f}", "A_swap", SERIES, N, range(200), frac=f)
            add(f"exp_frac{f}", "B_crn", B_SERIES, N, range(20), frac=f)
    if not only or "placement" in only:
        for pl in ("random", "degree", "betweenness"):
            add(f"exp_place_{pl}", "A_swap", SERIES, N, range(200), placement=pl)
            add(f"exp_place_{pl}", "B_crn", B_SERIES, N, range(20), placement=pl)
    if not only or "intensity" in only:
        for it in (0.25, 0.5, 0.75, 1.0):
            add(f"exp_int{it}", "A_swap", SERIES, N, range(200), intensity=it)
            add(f"exp_int{it}", "B_crn", B_SERIES, N, range(20), intensity=it)
    if not only or "physics" in only:
        for name, ov in PHYSICS.items():
            add(f"exp_phys_{name}", "C", [("grid", 0)], 24, range(10), overrides=ov)
    return tasks


def cmd_run(args):
    tasks = build(args.only)
    logdir = ROOT / "results" / "raw" / "expansions_logs"
    logdir.mkdir(parents=True, exist_ok=True)
    if args.shard is None:
        write_manifest(campaign_manifest_path(logdir, "run_expansions"),
                       {"n_tasks": len(tasks), "only": args.only, "workers": args.workers})
        extra = ["--only", *args.only] if args.only else []
        procs = [subprocess.Popen([sys.executable, __file__, "run", "--workers", str(args.workers), "--shard", str(k),
                                   *extra], stdout=open(logdir / f"shard{k}.out", "w"), stderr=subprocess.STDOUT)
                 for k in range(args.workers)]
        (logdir / "shard_pids.txt").write_text(" ".join(str(p.pid) for p in procs), encoding="utf-8")
        for p in procs:
            p.wait()
        return
    mine = tasks[args.shard::args.workers]
    with open(logdir / f"batch_shard{args.shard}.log", "a", encoding="utf-8") as log:
        for i, t in enumerate(mine):
            path, dt, status = _task(t)
            log.write(f"{time.strftime('%H:%M:%S')} {i + 1}/{len(mine)} {dt:7.1f}s {status[:2000]} {path}" + chr(10))
            log.flush()


def cmd_analyze(args):
    sys.path.insert(0, str(ROOT / "scripts"))
    from analyze_replication import paired, per_run, summarize
    rows = []
    for d in sorted((ROOT / "results" / "raw").glob("exp_*")):
        frames = [pd.read_csv(f, low_memory=False) for f in d.glob("*/*.csv.gz")]
        if not frames:
            continue
        df = pd.concat(frames, ignore_index=True)
        s = summarize(paired(per_run(df)))
        s.insert(0, "experiment", d.name)
        rows.append(s)
    out = pd.concat(rows, ignore_index=True)
    out.to_csv(ROOT / "results" / "processed" / "expansions_summary.csv", index=False)
    figures(out)
    with pd.option_context("display.width", 220, "display.max_rows", 500):
        print(out[["experiment", "level", "series", "n", "seeds", "Tp", "Ta", "Ts", "Ts_lo", "Ts_hi", "Ts_elig",
                   "elig_share", "Us"]].round(2).to_string())


SERIES_ORDER = ["grid", "ba1", "ba3", "ba5", "er0.1", "er0.3", "er0.5"]
PAL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6"]   # reference order
MKS = ["o", "s", "^", "D", "v", "P", "X"]
LBL = {"grid": "grade", "ba1": "BA m=1", "ba3": "BA m=3", "ba5": "BA m=5", "er0.1": "ER p=0.1",
       "er0.3": "ER p=0.3", "er0.5": "ER p=0.5"}


def _style(ax):
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(colors="#6b6b66", labelsize=8)
    ax.grid(axis="y", color="#dcdcd6", lw=0.6)
    ax.set_axisbelow(True)
    ax.axhline(0, color="#6b6b66", lw=0.8)


def figures(out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figdir = ROOT / "results" / "figures"
    for kind, prefix, xlab, conv in (("frac", "exp_frac", "fração de atacantes (%)", lambda x: 100 * float(x)),
                                     ("int", "exp_int", "intensidade (prob. de sabotar swap elegível)", float)):
        sub = out[out.experiment.str.startswith(prefix)].copy()
        if sub.empty:
            continue
        sub["x"] = sub.experiment.str[len(prefix):].map(conv)
        fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.4))
        for ax, lv in zip(axes, ("A_swap", "B_crn")):
            _style(ax)
            for i, s_ in enumerate(SERIES_ORDER):
                d = sub[(sub.level == lv) & (sub.series == s_)].sort_values("x")
                if d.empty:
                    continue
                ax.fill_between(d.x, d.Ts_lo, d.Ts_hi, color=PAL[i], alpha=0.12, lw=0)
                ax.plot(d.x, d.Ts, color=PAL[i], marker=MKS[i], ms=4, lw=1.8, label=LBL[s_])
            ax.set_title({"A_swap": "A-swap (200 sementes)", "B_crn": "B-crn SeQUeNCe (20 sementes)"}[lv],
                         fontsize=10, loc="left")
            ax.set_xlabel(xlab, fontsize=9, color="#6b6b66")
        axes[0].set_ylabel("Ts (p.p.), n = 48", fontsize=9, color="#6b6b66")
        h, lab = axes[0].get_legend_handles_labels()
        fig.legend(h, lab, loc="lower center", ncol=7, fontsize=8, frameon=False)
        fig.tight_layout(rect=(0, 0.08, 1, 1))
        fig.savefig(figdir / f"expansion_{kind}.png", dpi=160)
        plt.close(fig)
    sub = out[out.experiment.str.startswith("exp_place_")].copy()
    if not sub.empty:
        sub["placement"] = sub.experiment.str[len("exp_place_"):]
        fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.4))
        for ax, lv in zip(axes, ("A_swap", "B_crn")):
            _style(ax)
            d = sub[sub.level == lv]
            series = [s_ for s_ in SERIES_ORDER if s_ in set(d.series)]
            for k, pl in enumerate(("random", "degree", "betweenness")):
                e = d[d.placement == pl].set_index("series").reindex(series)
                x = np.arange(len(series)) + (k - 1) * 0.27
                ax.bar(x, e.Ts, width=0.25, color=PAL[k], label={"random": "aleatório", "degree": "maior grau",
                                                                  "betweenness": "maior betweenness"}[pl])
                ax.errorbar(x, e.Ts, yerr=[e.Ts - e.Ts_lo, e.Ts_hi - e.Ts], fmt="none", ecolor="#1f1f1e", lw=0.8)
            ax.set_xticks(np.arange(len(series)), [LBL[s_] for s_ in series], fontsize=8)
            ax.set_title({"A_swap": "A-swap", "B_crn": "B-crn SeQUeNCe"}[lv], fontsize=10, loc="left")
        axes[0].set_ylabel("Ts (p.p.), n = 48, 20 % atacantes", fontsize=9, color="#6b6b66")
        axes[0].legend(fontsize=8, frameon=False)
        fig.tight_layout()
        fig.savefig(figdir / "expansion_placement.png", dpi=160)
        plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "analyze"])
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--shard", type=int, default=None)
    args = ap.parse_args()
    cmd_run(args) if args.cmd == "run" else cmd_analyze(args)


if __name__ == "__main__":
    main()
