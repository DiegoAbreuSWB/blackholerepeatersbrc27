"""Run an SBRC closed-loop campaign in independent worker processes (resumable by content key).

    python scripts/sbrc/run_campaign.py CAMPAIGN.yaml --out results/sbrc/<id> [--workers 7] [--thresholds FILE]
           [--retries 3] [--only-pending-count]

The driver expands the campaign (``qra.control.campaign.expand``), writes the pending scenarios (key not current or
a file damaged) to ``<out>/_order.json`` in a fixed order, starts ``--workers`` processes (``--worker k --of N``),
each running every N-th pending scenario, and restarts the campaign pass while scenarios remain pending (at most
``--retries`` passes: a worker that dies on a host fault, e.g. a Python fatal error under memory pressure, loses
only its current scenario). Windows idle sleep is held off while the driver runs (keep_awake). Worker progress:
``<out>/_logs/worker_<k>.jsonl`` (one JSON line per scenario). Completeness: ``--only-pending-count``.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from qra.control import campaign as cp  # noqa: E402


def _scenarios(args) -> list[dict]:
    thr = json.loads(Path(args.thresholds).read_text(encoding="utf-8")) if args.thresholds else None
    return cp.expand(cp.load_campaign(args.campaign), thr)


def pending(scs, out) -> list[dict]:
    return [s for s in scs if not cp.is_done(out, s)]


def worker(args) -> int:
    order = json.loads(Path(args.order).read_text(encoding="utf-8"))
    mine = [s for i, s in enumerate(order) if i % args.of == args.worker]
    log = Path(args.out) / "_logs" / f"worker_{args.worker}.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    for sc in mine:
        t0 = time.time()
        try:
            r = cp.run_scenario(sc, args.out)
        except Exception as e:   # noqa: BLE001 -- recorded, the scenario stays pending
            r = dict(scenario_id=cp.scenario_id(sc), status="error", error=repr(e), tb=traceback.format_exc()[-2000:])
        r["t_end_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        r["elapsed_s"] = round(time.time() - t0, 1)
        with log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(r, default=str) + "\n")
    return 0


def driver(args) -> int:
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    scs = _scenarios(args)
    todo = pending(scs, out)
    print(f"{len(todo)} of {len(scs)} scenarios pending", flush=True)
    if args.only_pending_count:
        return 0
    awake = None
    if os.name == "nt":
        awake = subprocess.Popen([sys.executable, str(ROOT / "scripts" / "benchmark" / "keep_awake.py"), str(os.getpid())])
    try:
        for attempt in range(args.retries + 1):
            todo = pending(scs, out)
            if not todo:
                break
            # cheap-first is not used: the order is fixed by the campaign (levels x arms x seeds), so a partial run
            # still covers every seed of the first cells
            order = out / "_order.json"
            order.write_text(json.dumps(todo, default=str), encoding="utf-8")
            n = min(args.workers, len(todo))
            print(f"pass {attempt}: {len(todo)} pending, {n} workers", flush=True)
            procs = [subprocess.Popen([sys.executable, __file__, "--worker", str(k), "--of", str(n), "--order", str(order),
                                       "--out", str(out)], cwd=str(ROOT)) for k in range(n)]
            codes = [p.wait() for p in procs]
            if any(codes):
                print(f"pass {attempt}: worker exit codes {codes}", flush=True)
        left = pending(scs, out)
        print(f"done: {len(scs) - len(left)} of {len(scs)} complete, {len(left)} pending", flush=True)
        (out / "_status.json").write_text(json.dumps(dict(campaign=str(args.campaign), n=len(scs), complete=len(scs) - len(left),
                                                          pending=[cp.scenario_id(s) for s in left]), indent=1),
                                          encoding="utf-8")
        return 0 if not left else 1
    finally:
        if awake is not None:
            awake.terminate()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("campaign", nargs="?")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--thresholds")
    ap.add_argument("--retries", type=int, default=3)
    ap.add_argument("--only-pending-count", action="store_true")
    ap.add_argument("--worker", type=int)
    ap.add_argument("--of", type=int)
    ap.add_argument("--order")
    args = ap.parse_args()
    if args.worker is not None:
        return worker(args)
    return driver(args)


if __name__ == "__main__":
    sys.exit(main())
