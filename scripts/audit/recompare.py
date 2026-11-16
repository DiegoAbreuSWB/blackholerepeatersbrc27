"""Audit: re-compare already regenerated files in results/audit/repro/<level>/ with results/raw/replication/<level>/.

Usage: python scripts/audit/recompare.py
"""
from pathlib import Path

import pandas as pd

from repro_subset import compare

ROOT = Path(__file__).resolve().parents[2]
REPRO = ROOT / "results" / "audit" / "repro"
rows = []
for f in sorted(REPRO.glob("*/*.csv.gz")):
    level = f.parent.name
    stored = ROOT / "results" / "raw" / "replication" / level / f.name
    if not stored.exists():
        continue
    rows.append({"level": level, "file": f.name, **compare(pd.read_csv(stored), pd.read_csv(f))})
df = pd.DataFrame(rows)
df.to_csv(REPRO / "comparison_all.csv", index=False)
print(df.groupby("level").identical.agg(["sum", "size"]))
print(df[~df.identical][["level", "file", "differing_cols", "max_abs_diff"]].to_string())
