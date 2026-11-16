"""Provenance manifest: versions, platform, source hashes (the project is not a git repository)."""
from __future__ import annotations

import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def source_hash() -> str:
    h = hashlib.sha256()
    for p in sorted((ROOT / "src").rglob("*.py")):
        h.update(p.relative_to(ROOT).as_posix().encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def manifest(extra: dict | None = None) -> dict:
    m = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "packages": {p: version(p) for p in ("sequence", "numpy", "scipy", "networkx", "pandas")},
        "qra_src_sha256": source_hash(),
        "command": " ".join(sys.argv),
    }
    if extra:
        m.update(extra)
    return m


def write_manifest(path: Path, extra: dict | None = None) -> dict:
    m = manifest(extra)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(m, indent=2, default=str), encoding="utf-8")
    return m
