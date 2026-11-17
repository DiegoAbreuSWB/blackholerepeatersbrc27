"""Driver of the final benchmark campaign (docs/benchmark/00_protocol.md v1 §8).

Runs ``scripts/framework_generate.py`` for each config in priority order (one dataset root per campaign under
``results/datasets/<campaign>``), retrying a campaign while scenarios are missing (a rerun only generates the
missing ones: the content key covers the generating code only), then the series pass ``bench_series.py`` of that
campaign. Logs go to ``results/benchmark/final/``. Re-running the driver resumes where it stopped.

Usage: python scripts/benchmark/run_final.py [--workers 7] [--retries 3] [--only NAME ...]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = sys.executable
ORDER = ["bench_final_main_ideal_low", "bench_final_main_ideal_diag", "bench_final_r1r2", "bench_final_ood_er_low",
         "bench_final_ood_er_diag", "bench_final_main_ideal_diagq05", "bench_final_main_nvdet_diag",
         "bench_final_main_nvdet_low", "bench_final_main_nv09_diag", "bench_final_main_nv09_low"]


def run(cmd: list[str], log: Path) -> int:
    with open(log, "a", encoding="utf-8") as fh:
        fh.write(f"\n### {time.strftime('%Y-%m-%d %H:%M:%S')} {' '.join(cmd)}\n")
        fh.flush()
        return subprocess.run(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT).returncode


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--retries", type=int, default=3)
    ap.add_argument("--only", nargs="*", default=None)
    a = ap.parse_args()
    logs = ROOT / "results" / "benchmark" / "final"
    logs.mkdir(parents=True, exist_ok=True)
    status = {}
    for name in ORDER if not a.only else [n for n in ORDER if n in a.only]:
        cfg = ROOT / "configs" / "benchmark" / "final" / f"{name}.yaml"
        out = ROOT / "results" / "datasets" / name
        rc = 1
        for attempt in range(1, a.retries + 1):
            print(f"{time.strftime('%H:%M:%S')} {name}: generate attempt {attempt}", flush=True)
            rc = run([PY, "scripts/framework_generate.py", str(cfg.relative_to(ROOT)), "--out",
                      str(out.relative_to(ROOT)), "--workers", str(a.workers)], logs / f"gen_{name}.log")
            if rc == 0:
                break
        status[name] = "generated" if rc == 0 else f"incomplete (rc={rc})"
        print(f"{time.strftime('%H:%M:%S')} {name}: {status[name]}", flush=True)
        rs = run([PY, "scripts/benchmark/bench_series.py", str(out.relative_to(ROOT)), "--out",
                  f"results/benchmark/final/series/{name}", "--workers", str(a.workers), "--force"],
                 logs / f"series_{name}.log")   # --force: shard composition depends on the scenario set
        status[name] += f"; series rc={rs}"
        print(f"{time.strftime('%H:%M:%S')} {name}: series rc={rs}", flush=True)
    print("DONE", status, flush=True)
    return 0 if all(v.startswith("generated") and v.endswith("rc=0") for v in status.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
