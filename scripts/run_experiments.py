"""Run the full GATE 5 batch in priority order (resumable: finished scenarios are skipped).

Priority: A_swap (200 seeds) -> B (30 seeds, all points) -> A_orig seeds 0-99 -> C subset
          (grid, ba3, er0.3; n = 12..48; 20 seeds) -> B_crn (30 seeds) -> A_orig seeds 100-199.
Usage: python scripts/run_experiments.py [--workers 6] [--only B C]

Each worker is an independent OS process that executes a disjoint interleaved shard of the task list
(task index % nshards == shard). No shared queues: concurrent.futures pools deadlocked on this Windows
setup (WinError 6 in the call queue). Finished scenarios are skipped, so any shard can be restarted.
"""
from __future__ import annotations

import argparse
import os
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import subprocess  # noqa: E402
import time  # noqa: E402

from qra.experiments.replication import ROOT, SERIES, SIZES, _task, series_name  # noqa: E402
from qra.metrics.provenance import campaign_manifest_path, write_manifest  # noqa: E402

ALL_SERIES = [(t, p) for t, p in SERIES]
C_SERIES = [("grid", 0), ("ba", 3), ("er", 0.3)]


def tasks_for(level, series, sizes, seeds, exp="replication", intensity=0.5):
    out = []
    for topo, param in series:
        for n in sorted(sizes, reverse=True):
            for s in seeds:
                out.append((exp, level, topo, param, n, s, intensity, "abort", 0.2, "random", None))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--shard", type=int, default=None)
    args = ap.parse_args()
    plan = [
        ("A_swap", tasks_for("A_swap", ALL_SERIES, SIZES, range(200))),
        ("B", tasks_for("B", ALL_SERIES, SIZES, range(30))),           # weakly paired (separate random streams)
        ("A_orig", tasks_for("A_orig", ALL_SERIES, SIZES, range(100))),
        ("C", tasks_for("C", C_SERIES, (12, 24, 36, 48), range(20))),  # common random numbers per request
        ("B_crn", tasks_for("B_crn", ALL_SERIES, SIZES, range(30))),   # B with common random numbers per request
        ("A_orig2", tasks_for("A_orig", ALL_SERIES, SIZES, range(100, 200))),
        # audit P1 follow-ups on the matched C subset (same graphs, attackers, targets and requests as C)
        ("B_crn_p1", tasks_for("B_crn_p1", C_SERIES, (12, 24, 36, 48), range(20))),
        ("C_v2", tasks_for("C_v2", C_SERIES, (12, 24, 36, 48), range(20))),
    ]
    tasks = [t for name, ts in plan if args.only is None or name in args.only for t in ts]
    logdir = ROOT / "results" / "raw" / "replication"
    logdir.mkdir(parents=True, exist_ok=True)
    if args.shard is None:   # coordinator: spawn one independent process per shard and wait
        write_manifest(campaign_manifest_path(logdir, "run_experiments"),
                       {"pid": os.getpid(), "n_tasks": len(tasks), "plan": [(n, len(t)) for n, t in plan],
                        "workers": args.workers})
        extra = ["--only", *args.only] if args.only else []
        procs = [subprocess.Popen([sys.executable, __file__, "--workers", str(args.workers), "--shard", str(k),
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


if __name__ == "__main__":
    main()
