"""Freeze a SHA-256 inventory of the project (code, configs, docs, results) before/after the audit.

Usage: python scripts/audit/hash_inventory.py <out.csv>
"""
from __future__ import annotations

import csv
import hashlib
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKIP_DIRS = {".venv", "__pycache__", ".pytest_cache", "qra.egg-info", "audit"}


def main(out: str) -> None:
    rows = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        rows.append((p.relative_to(ROOT).as_posix(), p.stat().st_size,
                     datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).isoformat(timespec="seconds"),
                     hashlib.sha256(p.read_bytes()).hexdigest()))
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["path", "bytes", "mtime_utc", "sha256"])
        w.writerows(rows)
    print(f"{len(rows)} files -> {out}")


if __name__ == "__main__":
    main(sys.argv[1])
