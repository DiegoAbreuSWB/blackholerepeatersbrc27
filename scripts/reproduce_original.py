"""GATE 5 — paired reproduction of the paper's topology experiment at levels A-orig, A-swap, B and C.

Examples:
  python scripts/reproduce_original.py --levels A_orig A_swap --seeds 200
  python scripts/reproduce_original.py --levels B --seeds 30
  python scripts/reproduce_original.py --levels C --seeds 30 --sizes 12 24 36 48 --series grid ba3 er0.3

Configuration (paper / original code): 20 % attackers (floor), one target per attacker matched to the
request source, attack intensity 0.4 relative to 0.8 (here: sabotage probability 0.5 on eligible swaps),
100 requests per run, 2 attempts (swap-failure budget 2), hop-count shortest paths.
"""
from __future__ import annotations

import argparse
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from qra.experiments.replication import ROOT, SERIES, SIZES, run_batch, series_name  # noqa: E402
from qra.metrics.provenance import campaign_manifest_path, write_manifest  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", default="replication")
    ap.add_argument("--levels", nargs="+", default=["A_orig", "A_swap"])
    ap.add_argument("--seeds", type=int, default=30)
    ap.add_argument("--seed0", type=int, default=0)
    ap.add_argument("--sizes", nargs="+", type=int, default=list(SIZES))
    ap.add_argument("--series", nargs="+", default=[series_name(t, p) for t, p in SERIES])
    ap.add_argument("--intensity", type=float, default=0.5)
    ap.add_argument("--variant", default="abort")
    ap.add_argument("--frac", type=float, default=0.2)
    ap.add_argument("--placement", default="random")
    ap.add_argument("--workers", type=int, default=None)
    args = ap.parse_args()
    smap = {series_name(t, p): (t, p) for t, p in SERIES}
    tasks = []
    for level in args.levels:
        for sname in args.series:
            topo, param = smap[sname]
            for n in args.sizes:
                for seed in range(args.seed0, args.seed0 + args.seeds):
                    tasks.append((args.exp, level, topo, param, n, seed, args.intensity, args.variant,
                                  args.frac, args.placement, None))
    # biggest jobs first for better load balancing
    tasks.sort(key=lambda t: (t[1].startswith("A"), -t[4]))
    t0 = time.time()
    write_manifest(campaign_manifest_path(ROOT / "results" / "raw" / args.exp, '_'.join(args.levels)),
                   {"args": vars(args), "n_tasks": len(tasks)})
    run_batch(tasks, args.workers, ROOT / "results" / "raw" / args.exp / "batch.log")
    print(f"{len(tasks)} tasks in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
