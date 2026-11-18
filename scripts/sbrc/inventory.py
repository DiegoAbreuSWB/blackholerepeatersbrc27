"""SHA-256 inventory of an SBRC campaign block (versioned in git instead of the raw per-scenario outputs).

    python scripts/sbrc/inventory.py results/sbrc/final/core [...]

Writes ``<root>/inventory.csv``: scenario id, content key, campaign, seed, file, SHA-256 (as recorded in each
``scenario.json`` and re-checked on disk), wall time. Exit code 1 if a recorded hash does not match the file.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pandas as pd


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    bad = 0
    for root in map(Path, sys.argv[1:]):
        rows = []
        for d in sorted(root.glob("scenario=*")):
            m = d / "scenario.json"
            if not m.exists():
                continue
            meta = json.loads(m.read_text(encoding="utf-8"))
            for f, h in sorted(meta["files"].items()):
                ok = sha(d / f) == h
                bad += not ok
                rows.append(dict(scenario_id=meta["scenario_id"], key=meta["key"], campaign=meta["scenario"].get("campaign"),
                                 seed=meta["scenario"]["seed"], file=f, sha256=h, ok=ok, wall_s=round(meta["wall_s"], 1)))
            rows.append(dict(scenario_id=meta["scenario_id"], key=meta["key"], campaign=meta["scenario"].get("campaign"),
                             seed=meta["scenario"]["seed"], file="scenario.json", sha256=sha(m), ok=True,
                             wall_s=round(meta["wall_s"], 1)))
        df = pd.DataFrame(rows)
        df.to_csv(root / "inventory.csv", index=False)
        print(f"{root}: {df.scenario_id.nunique() if len(df) else 0} scenarios, {len(df)} files, "
              f"{int((~df.ok).sum()) if len(df) else 0} mismatches")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
