"""Audit: regenerate A-level files (cheap) and compare with stored ones.

Targets: (i) every A_orig file written before the last edit of level_a.py + 10 min (suspected stale code),
(ii) a random sample (seed 2026) of the other A_orig and A_swap files.
Writes results/audit/repro_level_a/{comparison.csv, <level>/<file>}.
"""
import os
import re
from pathlib import Path

import numpy as np
import pandas as pd

from qra.experiments.replication import make_scenario, run_level
from repro_subset import compare

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "results" / "raw" / "replication"
OUT = ROOT / "results" / "audit" / "repro_level_a"
PAT = re.compile(r"(grid|ba|er)([\d.]*)_n(\d+)_s(\d+)\.csv\.gz")
t_edit = os.path.getmtime(ROOT / "src" / "qra" / "experiments" / "level_a.py")


def parse(name):
    topo, param, n, seed = PAT.fullmatch(name).groups()
    return topo, (int(param) if topo == "ba" else float(param)) if param else 0, int(n), int(seed)


rng = np.random.default_rng(2026)
jobs = []
a_files = sorted((RAW / "A_orig").glob("*.csv.gz"))
early = [f for f in a_files if os.path.getmtime(f) < t_edit + 600]
rest = [f for f in a_files if f not in set(early)]
jobs += [("A_orig", f, "early") for f in early]
jobs += [("A_orig", rest[i], "random") for i in rng.choice(len(rest), 200, replace=False)]
s_files = sorted((RAW / "A_swap").glob("*.csv.gz"))
jobs += [("A_swap", s_files[i], "random") for i in rng.choice(len(s_files), 200, replace=False)]

rows = []
for level, f, group in jobs:
    topo, param, n, seed = parse(f.name)
    df = run_level(level, make_scenario(topo, param, n, seed), intensity=0.5, variant="abort")
    df["intensity"], df["variant"], df["frac"], df["placement"] = 0.5, "abort", 0.2, "random"
    out = OUT / level / f.name
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False, compression="gzip")
    stored = pd.read_csv(f)
    rows.append({"level": level, "group": group, "file": f.name, "stored_mtime": pd.Timestamp(os.path.getmtime(f), unit="s"),
                 "succ_stored": int(stored.success.sum()), "succ_new": int(df.success.sum()),
                 **compare(stored, pd.read_csv(out))})
res = pd.DataFrame(rows)
res.to_csv(OUT / "comparison.csv", index=False)
print(res.groupby(["level", "group"]).identical.agg(["sum", "size"]))
print(res[~res.identical][["level", "group", "file", "stored_mtime", "succ_stored", "succ_new"]].to_string())
