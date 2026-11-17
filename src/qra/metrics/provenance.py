"""Provenance: versions, platform, source hashes, per-output manifests and content-keyed caching.

Every result file gets a sidecar ``<file>.manifest.json`` holding a content key
``sha256(canonical spec || source hash of the generating code || package versions)`` and the SHA-256 of the data it
describes. A cached result is reused only when its sidecar key equals the key of the run being requested (audit
findings P2/P3: manifests were overwritten and the cache was keyed by file path only).

The generating code is ``src/`` minus :data:`ANALYSIS_ONLY` (the benchmark analysis package, which no generator
imports: ``tests/test_provenance.py`` checks it), so editing detectors or reports does not invalidate the keys of
generated campaigns. Manifests record both the generator hash (``qra_generator_src_sha256``) and the hash of the
whole tree (``qra_src_sha256``).
"""
from __future__ import annotations

import functools
import hashlib
import json
import os
import platform
import sys
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PACKAGES = ("sequence", "numpy", "scipy", "networkx", "pandas")
LEGACY_ENV = "QRA_ALLOW_LEGACY_CACHE"


# analysis-only packages: never imported while generating data, excluded from the content key
ANALYSIS_ONLY = ("src/qra/benchmark/",)


def source_hash(exclude: tuple = ()) -> str:
    h = hashlib.sha256()
    for p in sorted((ROOT / "src").rglob("*.py")):
        rel = p.relative_to(ROOT).as_posix()
        if any(rel.startswith(e) for e in exclude):
            continue
        h.update(rel.encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def generator_source_hash() -> str:
    return source_hash(exclude=ANALYSIS_ONLY)


@functools.lru_cache(maxsize=1)
def _source_hash_cached() -> str:
    return generator_source_hash()


@functools.lru_cache(maxsize=1)
def package_versions() -> dict:
    return {"python": sys.version.split()[0], **{p: version(p) for p in PACKAGES}}


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def manifest(extra: dict | None = None) -> dict:
    m = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "packages": {p: version(p) for p in PACKAGES},
        "qra_src_sha256": source_hash(),
        "qra_generator_src_sha256": generator_source_hash(),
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


def campaign_manifest_path(directory: Path, name: str) -> Path:
    """Timestamped campaign manifest: never overwritten by a later invocation."""
    return directory / f"manifest_{name}_{utc_stamp()}.json"


# ---------------------------------------------------------------------------------------------
# Per-output sidecar manifests and content-keyed cache
# ---------------------------------------------------------------------------------------------
def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)


def run_key(spec: dict) -> str:
    """Content key of a run: what was asked (spec), which code ran it, and with which libraries."""
    payload = canonical({"spec": spec, "src": _source_hash_cached(), "packages": package_versions()})
    return hashlib.sha256(payload.encode()).hexdigest()


def sidecar_path(out: Path) -> Path:
    out = Path(out)
    return out.with_name(out.name + ".manifest.json")


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_sidecar(out: Path, spec: dict, extra: dict | None = None) -> dict:
    """Write ``<out>.manifest.json`` atomically, after the data file itself is complete."""
    out = Path(out)
    m = manifest({"key": run_key(spec), "spec": spec, "data_file": out.name, "data_sha256": file_sha256(out),
                  **(extra or {})})
    side = sidecar_path(out)
    tmp = side.with_name(side.name + ".tmp")
    tmp.write_text(json.dumps(m, indent=2, default=str), encoding="utf-8")
    os.replace(tmp, side)
    return m


def cache_status(out: Path, spec: dict) -> str:
    """'missing' | 'valid' | 'stale' (other code/spec) | 'corrupt' (data changed) | 'legacy' (no sidecar)."""
    out = Path(out)
    if not out.exists():
        return "missing"
    side = sidecar_path(out)
    if not side.exists():
        return "legacy"
    try:
        m = json.loads(side.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "stale"
    if m.get("key") != run_key(spec):
        return "stale"
    if m.get("data_sha256") != file_sha256(out):
        return "corrupt"
    return "valid"


def reuse_allowed(status: str) -> bool:
    """Valid results are reused; legacy results (written before sidecars existed) only on explicit request."""
    return status == "valid" or (status == "legacy" and os.environ.get(LEGACY_ENV) == "1")
