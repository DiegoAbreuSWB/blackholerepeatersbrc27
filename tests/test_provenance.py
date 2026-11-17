"""Per-output sidecar manifests and content-keyed cache (audit findings P2/P3)."""
from __future__ import annotations

import json

import pandas as pd
import pytest

import qra.experiments.replication as rep
from qra.metrics import provenance as pv

TASK = ("_prov", "A_swap", "grid", 0, 12, 3, 0.5, "abort", 0.2, "random", None)


@pytest.fixture
def sandbox(tmp_path, monkeypatch):
    monkeypatch.setattr(rep, "ROOT", tmp_path)
    monkeypatch.delenv(pv.LEGACY_ENV, raising=False)
    return tmp_path / "results" / "raw" / "_prov" / "A_swap" / "grid_n12_s3.csv.gz"


def test_generation_never_imports_the_analysis_only_packages():
    """The content key excludes ``pv.ANALYSIS_ONLY``; that is sound only if no generator imports those packages."""
    import subprocess
    import sys
    code = ("import sys; import qra.framework.runner, qra.experiments.sequence_net, qra.framework.attacks, "
            "qra.framework.topologies, qra.framework.traffic, qra.quantum.protocols; "
            "bad = sorted(m for m in sys.modules if m.startswith('qra.benchmark')); print(bad); sys.exit(1 if bad else 0)")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=str(pv.ROOT),
                       env={**__import__("os").environ, "PYTHONPATH": str(pv.ROOT / "src")})
    assert r.returncode == 0, r.stdout + r.stderr


def test_analysis_only_code_is_excluded_from_the_run_key():
    assert pv.generator_source_hash() != pv.source_hash()
    assert pv._source_hash_cached() == pv.generator_source_hash()


def test_run_key_is_deterministic_and_spec_sensitive():
    a = pv.run_key({"x": 1, "y": [1, 2]})
    assert a == pv.run_key({"y": [1, 2], "x": 1})          # key order irrelevant
    assert a != pv.run_key({"x": 2, "y": [1, 2]})


def test_task_writes_sidecar_and_reuses_only_valid_results(sandbox):
    path, _, status = rep._task(TASK)
    assert status == "ok" and sandbox.exists()
    side = json.loads(pv.sidecar_path(sandbox).read_text(encoding="utf-8"))
    assert side["key"] == pv.run_key(rep.task_spec(TASK, None, None))
    assert side["data_sha256"] == pv.file_sha256(sandbox) and side["spec"]["level"] == "A_swap"
    assert rep._task(TASK)[2] == "cached(valid)"
    # a different request for the same output path is never served from the cache
    other = TASK[:6] + (0.75,) + TASK[7:]
    assert pv.cache_status(sandbox, rep.task_spec(other, None, None)) == "stale"
    assert rep._task(other)[2] == "ok(recomputed stale)"


def test_tampered_data_is_detected_and_recomputed(sandbox):
    rep._task(TASK)
    df = pd.read_csv(sandbox)
    df.loc[0, "success"] = 1 - df.loc[0, "success"]
    df.to_csv(sandbox, index=False, compression="gzip")
    assert pv.cache_status(sandbox, rep.task_spec(TASK, None, None)) == "corrupt"
    assert rep._task(TASK)[2] == "ok(recomputed corrupt)"


def test_legacy_files_are_reused_only_on_explicit_request(sandbox, monkeypatch):
    rep._task(TASK)
    pv.sidecar_path(sandbox).unlink()                       # a file written before sidecars existed
    assert pv.cache_status(sandbox, rep.task_spec(TASK, None, None)) == "legacy"
    monkeypatch.setenv(pv.LEGACY_ENV, "1")
    assert rep._task(TASK)[2] == "cached(legacy)"
    monkeypatch.delenv(pv.LEGACY_ENV)
    assert rep._task(TASK)[2] == "ok(recomputed legacy)"
    assert pv.sidecar_path(sandbox).exists()


def test_campaign_manifests_are_not_overwritten(tmp_path):
    a = pv.campaign_manifest_path(tmp_path, "x")
    assert a.name.startswith("manifest_x_") and a.name.endswith("Z.json")
