"""Audit A3: run the test suite against each reversible mutant (scripts/audit/mutants.py).

A mutant is KILLED when at least one test fails. Output: results/audit/mutation/<mutant>.txt and summary.csv.
Usage: python scripts/audit/run_mutants.py [mutant ...]
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "audit" / "mutation"
PY = ROOT / ".venv" / "Scripts" / "python.exe"
SW, MH, MD, BH, LA = (f"tests/{f}.py" for f in ("test_swapping_physics", "test_multihop_swapping",
                                                 "test_memory_decoherence", "test_black_hole_attack", "test_level_a"))
PLAN = {
    "none": [SW, MH, MD, BH, LA],              # control: everything must pass
    "corr_swap_xz": [SW, MH, BH],
    "corr_none": [SW, MH, BH],
    "corr_drop_z": [SW, MH, BH],
    "bsm_no_h": [SW, MH, BH],
    "bsm_no_cnot": [SW, MH, BH],
    "oracle_corr_swap": [SW],
    "corr_and_oracle_swap": [SW, MH, BH],
    "decohere_noop": [MD],
    "decohere_time_unit": [MD],
    "gate_noise_off": [MD],
    "fastbk_p_eta": [MD],
    "atten_units": [MD, MH],
    "attack_elig_always": [BH],
    "attack_intensity_ignored": [BH],
    "metric_assume_perfect": [MD, BH, MH],
    "level_a_pnet": [LA],
}


def parse(txt: str) -> dict:
    """Counts from pytest's progress lines (this pytest build omits the final summary line under -q)."""
    prog = "".join(re.findall(r"^([.FEsx]+)\s+\[", txt, flags=re.M))
    failed = sorted(set(re.findall(r"^FAILED (\S+)", txt, flags=re.M)))
    return dict(passed=prog.count("."), failed=prog.count("F"), errors=prog.count("E"),
                killed=bool(failed) or "E" in prog,
                failing_tests=";".join(f.split("::", 1)[1] for f in failed))


def recount():
    rows = [dict(mutant=m, files=" ".join(Path(f).stem for f in PLAN[m]),
                 **parse((OUT / f"{m}.txt").read_text(encoding="utf-8"))) for m in PLAN if (OUT / f"{m}.txt").exists()]
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "summary.csv", index=False)
    print(df[["mutant", "passed", "failed", "errors", "killed"]].to_string())


def main(names):
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in names:
        env = dict(os.environ, QRA_MUTANT="" if name == "none" else name,
                   PYTHONPATH=str(ROOT / "scripts" / "audit"))
        t0 = time.time()
        r = subprocess.run([str(PY), "-m", "pytest", "-q", "-p", "mutants", "-p", "no:cacheprovider", "-rf",
                            "--tb=no", *PLAN[name]], cwd=ROOT, env=env, capture_output=True, text=True)
        txt = r.stdout + r.stderr
        (OUT / f"{name}.txt").write_text(txt, encoding="utf-8")
        rows.append(dict(mutant=name, files=" ".join(Path(f).stem for f in PLAN[name]), **parse(txt),
                         wall_s=round(time.time() - t0, 1)))
        print(rows[-1], flush=True)
        pd.DataFrame(rows).to_csv(OUT / "summary.csv", index=False)


if __name__ == "__main__":
    if sys.argv[1:] == ["--recount"]:
        recount()
    else:
        main(sys.argv[1:] or list(PLAN))
