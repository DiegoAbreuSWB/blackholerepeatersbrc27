"""Analysis of the final benchmark campaign, end to end (docs/benchmark/00_protocol.md v1 §9).

Uses every final campaign whose generation and series are complete (or ``--only``), and runs, in order:
``bench_evaluate.py --ml`` (main + r1r2 in distribution, OOD as test only) -> ``bench_report.py`` ->
``r1r2_identifiability.py`` -> ``forward_check.py`` -> ``package_dataset.py`` -> ``paper_numbers.py``.
Outputs under ``results/benchmark/final/`` and ``paper/generated/``. Each step is logged; a failed step stops the run.

Usage: python scripts/benchmark/analyze_final.py [--skip-package] [--verify 1] [--steps evaluate report ...]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = sys.executable
FINAL = ROOT / "results" / "benchmark" / "final"
CAMPAIGNS = ["bench_final_main_ideal_low", "bench_final_main_ideal_diag", "bench_final_main_ideal_diagq05",
             "bench_final_main_nvdet_low", "bench_final_main_nvdet_diag", "bench_final_main_nv09_low",
             "bench_final_main_nv09_diag", "bench_final_r1r2", "bench_final_ood_er_low", "bench_final_ood_er_diag"]
STEPS = ("evaluate", "report", "ident", "forward", "package", "numbers")


def complete(name: str) -> bool:
    s = FINAL / "series" / name
    return all((s / d).exists() and any((s / d).glob("shard*.parquet")) for d in ("series", "features", "meta"))


def run(cmd: list[str], log: str) -> None:
    print(f"{time.strftime('%H:%M:%S')} {' '.join(cmd[1:3])} ...", flush=True)
    with open(FINAL / log, "w", encoding="utf-8") as fh:
        r = subprocess.run(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT)
    if r.returncode:
        raise SystemExit(f"step failed (rc={r.returncode}): see {FINAL / log}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", nargs="*", default=list(STEPS))
    ap.add_argument("--verify", type=int, default=1, help="scenarios regenerated per verified campaign")
    ap.add_argument("--verify-campaigns", nargs="*", default=["bench_final_main_ideal_low", "bench_final_r1r2"])
    a = ap.parse_args()
    names = [n for n in CAMPAIGNS if complete(n)]
    missing = [n for n in CAMPAIGNS if n not in names]
    print(f"complete: {names}\nmissing: {missing}", flush=True)
    ind = [f"results/benchmark/final/series/{n}::results/datasets/{n}" for n in names if "_ood_" not in n]
    ood = [f"results/benchmark/final/series/{n}::results/datasets/{n}" for n in names if "_ood_" in n]
    series = [f"results/benchmark/final/series/{n}" for n in names]
    if "evaluate" in a.steps:
        run([PY, "scripts/benchmark/bench_evaluate.py", "--series", *ind, *(["--ood", *ood] if ood else []), "--ml",
             "--train-split", "train", "--calib-split", "val", "--fixed-calib-splits", "train,val",
             "--test-split", "test", "--out", "results/benchmark/final/eval"], "evaluate.log")
    if "report" in a.steps:
        run([PY, "scripts/benchmark/bench_report.py", "--eval", "results/benchmark/final/eval", "--series", *series,
             "--out", "results/benchmark/final/report"], "report.log")
    if "ident" in a.steps and "bench_final_r1r2" in names:
        run([PY, "scripts/benchmark/r1r2_identifiability.py", "results/datasets/bench_final_r1r2", "--out",
             "results/benchmark/final/r1r2_ident"], "r1r2_ident.log")
    if "forward" in a.steps:
        roots = [f"results/datasets/{n}" for n in names if "_ood_" not in n]
        run([PY, "scripts/benchmark/forward_check.py", *roots, "--out", "results/benchmark/final/forward_check"],
            "forward_check.log")
    if "package" in a.steps:
        roots = [f"results/datasets/{n}" for n in names]
        cfgs = [f"configs/benchmark/final/{n}.yaml" for n in names]
        run([PY, "scripts/benchmark/package_dataset.py", *roots, "--out", "results/benchmark/final/dataset",
             "--version", "qbha-ids-bench-1.0", "--configs", *cfgs, "--verify", str(a.verify),
             "--verify-roots", *[f"results/datasets/{n}" for n in a.verify_campaigns if n in names]],
            "package.log")
    if "numbers" in a.steps:
        run([PY, "scripts/benchmark/paper_numbers.py", "--report", "results/benchmark/final/report",
             "--eval", "results/benchmark/final/eval", "--ident", "results/benchmark/final/r1r2_ident",
             "--forward", "results/benchmark/final/forward_check", "--dry", "results/benchmark/final/dry_check.csv",
             "--out", "paper/generated", "--check", "paper/main.tex"], "paper_numbers.log")
    print(f"{time.strftime('%H:%M:%S')} done; missing campaigns: {missing}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
