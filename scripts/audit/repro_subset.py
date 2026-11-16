"""Audit A2/A6: regenerate a small deterministic subset of stored scenarios with the CURRENT code and
compare them with the stored raw files, column by column (wall-clock column excluded).

Writes results/audit/repro/<level>/<file> and results/audit/repro/comparison.csv. Never touches results/raw.

Usage: python scripts/audit/repro_subset.py [--levels A_orig A_swap B B_crn C]
"""
from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np
import pandas as pd

from qra.experiments.replication import LEVEL_PROFILES, make_scenario, run_level, series_name
from qra.metrics.provenance import write_manifest
from qra.physical.params import load_profile

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "audit" / "repro"
SERIES = [("grid", 0), ("ba", 1), ("ba", 3), ("ba", 5), ("er", 0.1), ("er", 0.3), ("er", 0.5)]

SUBSET = {
    "A_orig": [(t, p, n, s) for t, p in SERIES for n in (12, 96) for s in (0, 150)],
    "A_swap": [(t, p, n, s) for t, p in SERIES for n in (12, 96) for s in (0, 150)],
    "B": [(t, p, 12, 0) for t, p in SERIES] + [("grid", 0, 24, 1)],
    "B_crn": [(t, p, 12, 0) for t, p in SERIES] + [("grid", 0, 24, 1)],
    "C": [("grid", 0, 12, 0), ("ba", 3, 12, 0), ("er", 0.3, 12, 0), ("er", 0.3, 24, 3)],
}


def regenerate(level, topo, param, n, seed) -> tuple[pd.DataFrame, float]:
    t0 = time.time()
    scn = make_scenario(topo, param, n, seed, frac=0.2, placement="random")
    hw, window = None, None
    prof = LEVEL_PROFILES[level]
    if prof is not None:
        hw = load_profile(ROOT / prof[0]).with_(**prof[1])
        window = prof[2]
    df = run_level(level, scn, hw, intensity=0.5, variant="abort", window_ps=window)
    df["intensity"], df["variant"], df["frac"], df["placement"] = 0.5, "abort", 0.2, "random"
    return df, time.time() - t0


def compare(stored: pd.DataFrame, new: pd.DataFrame) -> dict:
    stored = stored.drop(columns=["wall_s"], errors="ignore")
    new = new.drop(columns=["wall_s"], errors="ignore")
    res = {"rows_stored": len(stored), "rows_new": len(new),
           "cols_missing": ";".join(sorted(set(stored) - set(new))),
           "cols_extra": ";".join(sorted(set(new) - set(stored)))}
    if len(stored) != len(new):
        res["identical"] = False
        return res
    diff_cols = []
    max_abs = 0.0
    for c in sorted(set(stored) & set(new)):
        a, b = stored[c], new[c]
        if pd.api.types.is_numeric_dtype(a) and pd.api.types.is_numeric_dtype(b):
            eq = np.isclose(a.to_numpy(float), b.to_numpy(float), rtol=0, atol=0, equal_nan=True)
            if not eq.all():
                diff_cols.append(f"{c}({(~eq).sum()})")
                max_abs = max(max_abs, float(np.nanmax(np.abs(a.to_numpy(float) - b.to_numpy(float)))))
        else:
            eq = (a.isna().to_numpy() & b.isna().to_numpy()) | (a.astype(str).to_numpy() == b.astype(str).to_numpy())
            if not eq.all():
                diff_cols.append(f"{c}({(~eq).sum()})")
    res["differing_cols"] = ";".join(diff_cols)
    res["max_abs_diff"] = max_abs
    res["identical"] = not diff_cols and not res["cols_missing"] and not res["cols_extra"]
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--levels", nargs="+", default=list(SUBSET))
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    write_manifest(OUT / f"manifest_repro_{'_'.join(args.levels)}.json", {"subset": {k: SUBSET[k] for k in args.levels}})
    rows = []
    for level in args.levels:
        for topo, param, n, seed in SUBSET[level]:
            name = f"{series_name(topo, param)}_n{n}_s{seed}.csv.gz"
            stored_path = ROOT / "results" / "raw" / "replication" / level / name
            new_path = OUT / level / name
            new_path.parent.mkdir(parents=True, exist_ok=True)
            df, wall = regenerate(level, topo, param, n, seed)
            df.to_csv(new_path, index=False, compression="gzip")
            new = pd.read_csv(new_path)              # same CSV round trip as the stored file
            stored = pd.read_csv(stored_path)
            r = {"level": level, "file": name, "wall_s": round(wall, 2), **compare(stored, new)}
            rows.append(r)
            print(r, flush=True)
            pd.DataFrame(rows).to_csv(OUT / f"comparison_{'_'.join(args.levels)}.csv", index=False)


if __name__ == "__main__":
    main()
