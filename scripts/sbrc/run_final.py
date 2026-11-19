"""Run the frozen SBRC final campaign in priority order (docs/sbrc/02_protocol.md §8), resumable.

    python scripts/sbrc/run_final.py [--workers 7] [--only calib,core,...]

Order: calibration (calib, calib_r1r2, calib_b05) -> thresholds (scripts/sbrc/calibrate.py, written once and then
frozen: an existing thresholds file is never recomputed) -> core -> diag -> r1r2 -> sens (-> r1r2_tie, D-final-1). Each block is
``scripts/sbrc/run_campaign.py`` (content-keyed: finished scenarios are skipped). Status: results/sbrc/final/_status.json.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CFG = ROOT / "configs" / "sbrc" / "final"
OUT = ROOT / "results" / "sbrc" / "final"
CALIB = ("calib", "calib_r1r2", "calib_b05")
BLOCKS = ("core", "diag", "r1r2", "sens", "r1r2_tie")  # r1r2_tie: additional arm (deviation D-final-1)


def run(cmd: list[str]) -> int:
    print(time.strftime("%H:%M:%S"), " ".join(cmd), flush=True)
    return subprocess.call(cmd, cwd=str(ROOT))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--only")
    args = ap.parse_args()
    only = set(args.only.split(",")) if args.only else None
    py = sys.executable
    status = {}
    import os
    # hold off Windows idle sleep for the whole pipeline (calibration step included; the first final run lost
    # ~10 h when the laptop slept during the threshold computation)
    awake = subprocess.Popen([py, str(ROOT / "scripts" / "benchmark" / "keep_awake.py"), str(os.getpid())])         if os.name == "nt" else None
    for c in CALIB:
        if only and c not in only:
            continue
        status[c] = run([py, "scripts/sbrc/run_campaign.py", str(CFG / f"{c}.yaml"), "--out", str(OUT / "calib"),
                         "--workers", str(args.workers)])
    thr = OUT / "thresholds.json"
    if not thr.exists():
        if any(status.get(c, 0) for c in CALIB) or (only and not set(CALIB) <= only):
            print("calibration incomplete: thresholds not written", flush=True)
            return 1
        if run([py, "scripts/sbrc/calibrate.py", str(OUT / "calib"), "--out", str(thr)]) or not thr.exists():
            print("calibration failed: thresholds not written", flush=True)
            return 1
    for b in BLOCKS:
        if only and b not in only:
            continue
        status[b] = run([py, "scripts/sbrc/run_campaign.py", str(CFG / f"{b}.yaml"), "--out", str(OUT / b),
                         "--workers", str(args.workers), "--thresholds", str(thr)])
    (OUT / "_status.json").write_text(json.dumps(status, indent=1), encoding="utf-8")
    print("exit codes:", status, flush=True)
    return 0 if not any(status.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
