"""Runner integration (docs/ids/07 Frente C): one tiny scenario through runner -> builder -> validator."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from qra.framework import builder, runner, spec, validator
from qra.routing.hops import HopRouting

ROOT = Path(__file__).resolve().parents[2]

TINY = {
    "spec_version": 1,
    "campaign": "test_runner",
    "topology": {"family": "ba", "n": 6, "param": 1},   # a tree: the central attacker is inside most routes
    "hardware": {"profile": "configs/ideal.yaml", "overrides": {"swap_success_prob": 0.8}},
    "traffic": {"model": "poisson", "n_requests": 30, "rate_per_s": 200, "window_ps": 10**10,
                "pair_distribution": "uniform"},
    # central attacker acting on every eligible swap during the whole run, so that actions are executed
    "attack": {"condition": "abort", "n_attackers": 1, "placement": "betweenness", "target_mode": "either",
               "intensity": 1.0, "schedule": {"model": "onset_range", "onset_frac": [0, 0], "duration_frac": [1, 1]}},
    "observation": {"controller": "center", "collection_delay_ps": [0, 10**9], "loss": [0, 0.1], "g3_budget": 0.5},
    "seeds": 1,
    "signalling": "causal",
}
WINDOWS = ((5 * 10**10, 25 * 10**9),)   # 50 ms windows, stride 25 ms (the run lasts ~0.15 s)


@pytest.fixture(scope="module")
def generated(tmp_path_factory):
    resolved = spec.expand_campaign(TINY)[0]
    root = tmp_path_factory.mktemp("ds")
    result = runner.run_scenario(resolved, root, windows=WINDOWS)
    return resolved, root, result


def test_scenario_runs_and_passes_every_validator_check(generated):
    resolved, root, res = generated
    sid = spec.scenario_id(resolved)
    assert res["status"] == "ok" and not res["censored"] and res["scenario_id"] == sid
    assert res["n_requests"] == 30 and sum(res["outcomes"].values()) == 30
    assert res["sim_events_executed"] > 0 and res["wall_s"] > 0 and res["split"] == "train"
    checks = validator.validate_scenario(root, sid)
    assert {c.name for c in checks} >= {"time_causality", "no_ground_truth_in_views", "actions_inside_schedule",
                                         "single_measurement_per_pair", "split_columns", "file_integrity"}
    assert all(c.passed for c in checks), [c for c in checks if not c.passed]
    campaign = validator.validate_campaign(root)
    assert campaign["passed"].all(), campaign[~campaign["passed"]].to_dict("records")

    tables = builder.read_scenario(root, sid)
    events = tables["g0_events"]
    assert events["g0_executed"].eq(True).any()                       # the attack path was exercised
    n_obs = len(spec.observation_variants(resolved))
    assert sum(name.startswith("g1_controller__") for name in tables) == n_obs == 4
    assert sum(name.startswith("features_window_50ms__") for name in tables) == n_obs
    assert {"g0_scenario", "g0_requests", "g0_truth", "g0_node_map", "g2_node", "labels_requests",
            "labels_window_50ms"} <= set(tables)
    side = json.loads(builder.sidecar_path(builder.index_path(root, sid)).read_text(encoding="utf-8"))
    assert side["run"]["sim_events_executed"] == res["sim_events_executed"] and side["spec"]["seed"] == 0


def test_no_ground_truth_column_reaches_a_non_g0_view(generated):
    resolved, root, _ = generated
    tables = builder.read_scenario(root, spec.scenario_id(resolved))
    for name, df in tables.items():
        if builder.view_of(name) == "G0":
            continue
        assert not [c for c in df.columns if str(c).lower().startswith("g0_")], name
        if builder.view_of(name) in builder.OBSERVABLE_VIEWS:
            assert not validator.forbidden_columns(df.columns), name
    for name in tables:
        if builder.view_of(name) in ("labels", "features"):
            assert set(tables[name]["split"]) == {"train"} and (tables[name]["sampling_weight"] == 1.0).all()


def test_rerun_is_cached_and_regeneration_is_byte_identical(generated, tmp_path):
    resolved, root, _ = generated
    assert runner.run_scenario(resolved, root, windows=WINDOWS)["status"] == "cached"
    again = runner.run_scenario(resolved, tmp_path, windows=WINDOWS)
    assert again["status"] == "ok"
    check = validator.compare_generations(root, tmp_path, spec.scenario_id(resolved))
    assert check.passed, check.detail


def test_wall_budget_censors_instead_of_crashing(tmp_path):
    resolved = spec.expand_campaign(TINY)[0]
    res = runner.run_scenario(resolved, tmp_path, windows=WINDOWS, wall_budget_s=0.0)
    sid = spec.scenario_id(resolved)
    assert res["status"] == "censored" and res["censored"] and "wall-time budget" in res["reason"]
    assert not builder.list_scenarios(tmp_path)                       # nothing partial in the dataset
    record = json.loads(runner.censored_path(tmp_path, sid).read_text(encoding="utf-8"))
    assert record["run"]["censored"] and record["wall_budget_s"] == 0.0
    assert runner.run_scenario(resolved, tmp_path, windows=WINDOWS, wall_budget_s=0.0)["status"] == "cached"


def test_damaged_or_deleted_data_file_is_regenerated_not_cached(generated, tmp_path):
    resolved, ref, _ = generated
    sid = spec.scenario_id(resolved)
    assert runner.run_scenario(resolved, tmp_path, windows=WINDOWS)["status"] == "ok"
    g1 = sorted(n for n in builder.read_index(tmp_path, sid)["tables"] if n.startswith("g1_controller__"))[0]
    builder.table_path(tmp_path, sid, g1).unlink()
    builder.table_path(tmp_path, sid, "g0_events").write_bytes(b"garbage")
    res = runner.run_scenario(resolved, tmp_path, windows=WINDOWS)
    assert res["status"] == "ok"                      # the index sidecar alone is not enough to skip it
    check = validator.compare_generations(ref, tmp_path, sid)
    assert check.passed, check.detail
    cached = runner.run_scenario(resolved, tmp_path, windows=WINDOWS)
    assert cached["status"] == "cached"
    # a cached row reports this call's wall time; the generation's own is kept apart
    assert cached["generated_wall_s"] == pytest.approx(res["wall_s"], rel=0.5)
    assert cached["wall_s"] < cached["generated_wall_s"]


def test_event_budget_censors_the_same_way_on_every_run(generated, tmp_path):
    resolved, ref, res = generated
    sid = spec.scenario_id(resolved)
    a = runner.run_scenario(resolved, tmp_path / "a", windows=WINDOWS, max_sim_events=500)
    b = runner.run_scenario(resolved, tmp_path / "b", windows=WINDOWS, max_sim_events=500)
    assert a["status"] == b["status"] == "censored" and a["censor_kind"] == "events"
    assert a["sim_events_executed"] == b["sim_events_executed"] == 500 and a["reason"] == b["reason"]
    assert "event budget of 500" in a["reason"] and not builder.list_scenarios(tmp_path / "a")
    assert runner.run_scenario(resolved, tmp_path / "a", windows=WINDOWS, max_sim_events=500)["status"] == "cached"
    assert runner.run_scenario(resolved, tmp_path / "a", windows=WINDOWS, max_sim_events=400)["status"] == "cached"
    # a larger event budget, or none, runs it again; a run within the budget is unchanged
    full = runner.run_scenario(resolved, tmp_path / "a", windows=WINDOWS,
                               max_sim_events=res["sim_events_executed"])
    assert full["status"] == "ok" and full["sim_events_executed"] == res["sim_events_executed"]
    assert not runner.censored_path(tmp_path / "a", sid).exists()
    check = validator.compare_generations(ref, tmp_path / "a", sid)
    assert check.passed, check.detail


def test_summary_counts_attack_actions(generated):
    resolved, root, res = generated
    events = builder.read_table(root, spec.scenario_id(resolved), "g0_events")
    assert res["n_attack_executed"] == int(events["g0_executed"].eq(True).sum()) > 0
    assert res["n_attack_decided"] == int(events["g0_decided"].eq(True).sum()) >= res["n_attack_executed"]


def test_smoke_campaign_exposes_every_attacked_scenario():
    """Every attacked smoke scenario has requests that an attacker can act on during its epoch: issued inside
    [t_on, t_off), routed through the attacker (not as an end node) and matching its target mode. With the MVP
    setting (target_mode source, intensity 0.5), most smoke attack scenarios had none and simulated exactly like
    their ``none`` twin."""
    resolved = spec.expand_campaign(str(ROOT / "configs" / "framework" / "smoke.yaml"))
    attacked = [r for r in resolved if r["attack"]["condition"] != "none"]
    assert attacked
    for r in attacked:
        setup = runner.build_run(r)
        routing = HopRouting(setup["graph"])
        mode, n = r["attack"]["target_mode"], 0
        for (src, dst), t in zip(setup["pairs"], setup["run_spec"].issue_times_ps):
            route = routing.route(src, dst) or []
            for a in setup["attackers"]:
                ends = {"source": {src}, "destination": {dst}, "either": {src, dst}}.get(mode)
                if setup["t_on_ps"] <= t < setup["t_off_ps"] and a in route[1:-1]                         and (ends is None or setup["targets"][a] in ends):
                    n += 1
        assert n >= 5 and r["attack"]["intensity"] == 1.0, (spec.scenario_id(r), n)


def test_shard_exits_when_its_coordinator_is_gone():
    """``framework_generate.watch_parent``: a shard whose coordinator is killed does not keep running."""
    parent = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(120)"])
    code = ("import sys, time; sys.path.insert(0, sys.argv[1]); import framework_generate as fg; "
            "fg.watch_parent(int(sys.argv[2]), poll_s=0.1); print('ready', flush=True); time.sleep(120)")
    child = subprocess.Popen([sys.executable, "-c", code, str(ROOT / "scripts"), str(parent.pid)],
                             stdout=subprocess.PIPE, text=True, env={**os.environ, "PYTHONWARNINGS": "ignore"})
    try:
        assert child.stdout.readline().strip() == "ready"
        assert child.poll() is None
        parent.kill()
        parent.wait()
        assert child.wait(timeout=30) == 3
    finally:
        for p in (parent, child):
            if p.poll() is None:
                p.kill()
                p.wait()
        child.stdout.close()
