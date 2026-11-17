"""Dataset builder, quality validator and baselines (Front C) on synthetic tables."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd
import pytest

from qra.framework import baselines as bl
from qra.framework import builder
from qra.framework import validator as va
from qra.framework._stats import (f1_threshold, fit_logistic, group_folds, precision_recall, predict_proba,
                                  roc_auc, standardize)
from qra.metrics.provenance import file_sha256, sidecar_path

W_PS = 1_000_000          # window width
N_WIN = 20                # windows per scenario
HORIZON = W_PS * N_WIN


# ---------------------------------------------------------------------------------------------
# Synthetic scenarios
# ---------------------------------------------------------------------------------------------
def _epochs(on: float | None, dur: float, rng) -> list[tuple[int, int]]:
    """One attack epoch ``[on, on + dur)`` (fractions of the horizon), or, without ``on``, one-window episodes
    drawn independently with probability ``dur`` (so the label does not depend on the time in the scenario)."""
    if on is None:
        starts = np.flatnonzero(rng.random(N_WIN) < dur) * W_PS
        return [(int(s), int(s) + W_PS) for s in starts] or [(0, W_PS)]
    return [(int(on * HORIZON), int(min(1.0, on + dur) * HORIZON))]


def make_scenario(seed: int, onset: float | None = None, duration: float = 0.4, n: int = 12,
                  family: str = "grid", load: float = 1e3, split: str = "train", permute: bool = True,
                  attacker: int | None = None) -> tuple[dict, dict]:
    rng = np.random.default_rng(seed)
    perm = rng.permutation(n) if permute else np.arange(n)
    uid = {v: f"u{int(p):02d}" for v, p in zip(range(n), perm)}
    att = int(rng.integers(n)) if attacker is None else attacker
    epochs = _epochs(onset, duration, rng)

    node_map = pd.DataFrame({"view": "G0", "node": [f"n{v}" for v in range(n)], "graph_node": list(range(n)),
                             "node_uid": [uid[v] for v in range(n)]})
    truth = pd.DataFrame({"node": [f"n{att}"] * len(epochs), "node_uid": [uid[att]] * len(epochs),
                          "is_attacker": [True] * len(epochs), "t_on_ps": [e[0] for e in epochs],
                          "t_off_ps": [e[1] for e in epochs]})
    # swaps: the attacker executes only inside its epochs; honest nodes never execute
    t = np.sort(rng.integers(0, HORIZON, 60))
    nodes = rng.integers(n, size=len(t))
    nodes[::3] = att
    executed = [bool(v == att and any(a <= tt < b for a, b in epochs)) for v, tt in zip(nodes, t)]
    events = pd.DataFrame({"t_ps": t.astype(np.int64), "kind": "SWAP", "request_id": np.arange(len(t)),
                           "node": [f"n{v}" for v in nodes], "g0_executed": executed})
    delay = rng.integers(0, 50_000, len(t))
    g1 = pd.DataFrame({"view": "G1", "kind": "SWAP", "request_id": pd.array(np.arange(len(t)), dtype="Int64"),
                       "observer": "controller", "trust": "possibly_compromised", "t_event_ps": t.astype(np.int64),
                       "t_available_ps": pd.array(t + delay, dtype="Int64"),
                       "node_uid": [uid[v] for v in nodes],
                       "reported_success": pd.array([not e for e in executed], dtype="boolean")})
    starts = np.arange(N_WIN, dtype=np.int64) * W_PS
    active = [any(a < s + W_PS and s < b for a, b in epochs) for s in starts]
    labels = pd.DataFrame({"window_id": np.arange(N_WIN, dtype=np.int64), "t_start_ps": starts,
                           "t_end_ps": starts + W_PS, "t_decision_ps": starts + W_PS, "attack_active": active,
                           "split": split, "sampling_weight": 1.0})
    tables = {"g0_events": events, "g0_truth": truth, "g0_node_map": node_map, "g1_controller": g1,
              "labels_window": labels}
    spec = {"topology": {"family": family, "n": n, "param": 0}, "traffic": {"rate_per_s": load}, "seed": seed}
    return tables, spec


def write_campaign(root, n_scen: int = 12, **kw) -> list[str]:
    rng = np.random.default_rng(123)
    sids = []
    for i in range(n_scen):
        split = ("train", "train", "val", "test")[i % 4]
        tables, spec = make_scenario(i, family=str(rng.choice(["grid", "ba"])), n=int(rng.choice([12, 24])),
                                     load=float(rng.choice([1e3, 2e3])), split=split, **kw)
        sid = f"s{i:03d}"
        builder.write_dataset(root, sid, tables, spec)
        sids.append(sid)
    return sids


def by_name(checks) -> dict:
    return {c.name: c for c in checks}


# ---------------------------------------------------------------------------------------------
# Builder
# ---------------------------------------------------------------------------------------------
def test_parquet_round_trip_partitions_and_byte_determinism(tmp_path):
    tables, spec = make_scenario(7)
    tables["g1_controller"]["route_uids"] = ["u01-u02-u03", None] * 30
    tables["labels_window"]["attacker_uids_executed"] = [["u01"], []] * 10
    idx_a = builder.write_dataset(tmp_path / "a", "sc1", tables, spec)
    builder.write_dataset(tmp_path / "b", "sc1", tables, spec)

    path = tmp_path / "a" / "view=G1" / "table=g1_controller" / "scenario=sc1" / "part-0.parquet"
    assert path.exists() and idx_a["tables"]["g1_controller"]["path"] == path.relative_to(tmp_path / "a").as_posix()
    assert idx_a["tables"]["labels_window"]["view"] == "labels"
    back = builder.read_scenario(tmp_path / "a", "sc1")
    assert set(back) == set(tables)
    for name, df in tables.items():
        if name == "labels_window":
            got = back[name].drop(columns="attacker_uids_executed")
            exp = df.drop(columns="attacker_uids_executed")
            assert [list(x) for x in back[name]["attacker_uids_executed"]] == list(df["attacker_uids_executed"])
        else:
            got, exp = back[name], df
        pd.testing.assert_frame_equal(got, exp.reset_index(drop=True))

    # identical input -> identical bytes, in another root and when rewritten in place
    for name, e in idx_a["tables"].items():
        assert file_sha256(tmp_path / "b" / e["path"]) == e["sha256"]
    ia, ib = builder.index_path(tmp_path / "a", "sc1"), builder.index_path(tmp_path / "b", "sc1")
    assert ia.read_bytes() == ib.read_bytes()
    before = path.read_bytes()
    builder.write_dataset(tmp_path / "a", "sc1", tables, spec)
    assert path.read_bytes() == before
    assert b"timestamp" not in ia.read_bytes()

    side = json.loads(sidecar_path(ia).read_text(encoding="utf-8"))
    assert side["data_sha256"] == file_sha256(ia) and side["spec"]["seed"] == 7 and side["scenario_id"] == "sc1"


def test_read_view_concatenates_scenarios_and_rewrite_drops_stale_tables(tmp_path):
    for i in range(3):
        tables, spec = make_scenario(i)
        builder.write_dataset(tmp_path, f"s{i}", tables, spec)
    g1 = builder.read_view(tmp_path, "g1", "g1_controller")
    assert list(g1["scenario_id"].unique()) == ["s0", "s1", "s2"] and len(g1) == 180
    assert builder.read_view(tmp_path, "G2", "g2_node").empty
    assert builder.list_scenarios(tmp_path) == ["s0", "s1", "s2"]

    tables, spec = make_scenario(0)
    del tables["g1_controller"]
    builder.write_dataset(tmp_path, "s0", tables, spec)
    assert not builder.table_path(tmp_path, "s0", "g1_controller").exists()
    assert set(builder.read_scenario(tmp_path, "s0")) == set(tables)


def test_unprefixed_or_unsafe_names_are_rejected(tmp_path):
    tables, spec = make_scenario(0)
    with pytest.raises(ValueError, match="view prefix"):
        builder.write_dataset(tmp_path, "s0", {"node_map": tables["g0_node_map"]}, spec)
    with pytest.raises(ValueError, match="scenario_id"):
        builder.write_dataset(tmp_path, "../evil", tables, spec)


def test_schema_units_and_observability_classes(tmp_path):
    g1 = pd.DataFrame({"t_event_ps": [1], "length_km": [2.0], "dark_count_hz": [10.0], "loss_prob": [0.1],
                       "attenuation_db_per_km": [0.2], "rate_per_s": [3.0], "outcome": ["SUCCESS"]})
    g0 = pd.DataFrame({"t_ps": [1], "g0_executed": [True], "node": ["n1"]})
    lab = pd.DataFrame({"attack_active": [True], "split": ["train"], "sampling_weight": [1.0]})
    tables = {"g1_controller": g1, "g0_events": g0, "labels_window": lab}
    schema = builder.write_schema(tmp_path, tables)
    cols = {t: {c["name"]: c for c in e["columns"]} for t, e in schema["tables"].items()}
    units = {n: c["unit"] for n, c in cols["g1_controller"].items()}
    assert units == {"t_event_ps": "ps", "length_km": "km", "dark_count_hz": "Hz", "loss_prob": "probability",
                     "attenuation_db_per_km": "dB/km", "rate_per_s": "1/s", "outcome": None}
    assert cols["g1_controller"]["outcome"]["observability"] == "controller_observable"
    assert cols["g0_events"]["g0_executed"]["observability"] == "ground_truth"
    assert cols["labels_window"]["attack_active"]["observability"] == "label"
    assert schema["tables"]["g0_events"]["view"] == "G0" and cols["g0_events"]["t_ps"]["dtype"] == "int64"
    assert json.loads((tmp_path / "schema.json").read_text(encoding="utf-8")) == schema

    # the schema read back from the files on disk is the same as the one built from the frames
    builder.write_dataset(tmp_path / "ds", "s0", tables, {"x": 1})
    assert builder.write_schema(tmp_path / "ds")["tables"] == schema["tables"]


def test_one_schema_per_table_and_hive_partitions_read_by_standard_readers(tmp_path):
    import pyarrow.dataset as ds

    # attacked scenarios first and in between: lists of strings, then lists that are all empty
    for i, uids in enumerate(([["u01"], []], [[], []], [["u02"], ["u03"]])):
        tables, spec = make_scenario(i)
        lab = tables["labels_window"].iloc[:2].assign(attacker_uids_executed=uids)
        # an attack-free scenario has no uid at all: all-missing object column, lists all empty
        lab["note"] = pd.Series([None, None], dtype=object) if i == 1 else ["x", None]
        builder.write_dataset(tmp_path, f"s{i}", {"labels_window": lab, "g1_controller": tables["g1_controller"]},
                              spec)
    tdir = tmp_path / "view=labels" / "table=labels_window"
    for path in (tdir, tmp_path / "view=G1" / "table=g1_controller"):
        table = ds.dataset(path, format="parquet", partitioning="hive").to_table()
        assert sorted(set(table.column("scenario").to_pylist())) == ["s0", "s1", "s2"]
    full = pd.read_parquet(tdir)
    assert len(full) == 6 and set(full["scenario"].astype(str)) == {"s0", "s1", "s2"}
    cols = {c["name"]: c["dtype"] for c in builder.write_schema(tmp_path)["tables"]["labels_window"]["columns"]}
    assert cols["attacker_uids_executed"] == "list<element: string>" and cols["note"] == "string"
    # a real dtype conflict is refused before anything is written
    tables, spec = make_scenario(3)
    bad = tables["labels_window"].iloc[:2].assign(attacker_uids_executed=[[], []], note=[1.5, 2.5])
    with pytest.raises(ValueError, match="note"):
        builder.write_dataset(tmp_path, "s3", {"labels_window": bad}, spec)
    assert not (tdir / "scenario=s3").exists() and "s3" not in builder.list_scenarios(tmp_path)


def test_release_tree_uses_salted_ids_and_carries_no_ground_truth(tmp_path):
    src, rel = tmp_path / "oracle", tmp_path / "release"
    for i in range(3):
        tables, spec = make_scenario(i)
        spec["attack"] = {"condition": "abort", "n_attackers": 1}
        feats = pd.DataFrame({"scenario_id": f"s{i}", "window_id": np.arange(N_WIN), "failure_rate": 0.1})
        builder.write_dataset(src, f"s{i}", {**tables, "features_window": feats}, spec)
    mapping = builder.write_release(src, rel, salt="secret", splits={"s0": "train", "s1": "test"})
    assert set(mapping) == {"s0", "s1", "s2"} and mapping["s0"] == builder.release_id("s0", "secret")
    assert builder.release_id("s0", "other") != mapping["s0"]
    rids = builder.list_scenarios(rel)
    assert sorted(rids) == sorted(mapping.values()) and not set(rids) & set(mapping)
    assert not list(rel.glob("view=G0")) and not list(rel.glob("view=labels"))
    assert not list((rel / builder.INDEX_DIR).glob("*.manifest.json"))
    for sid, rid in mapping.items():
        raw = builder.index_path(rel, rid).read_text(encoding="utf-8")
        assert sid not in raw and "abort" not in raw and "spec" not in raw and "g0_" not in raw
        idx = builder.read_index(rel, rid)
        assert set(idx["tables"]) == {"g1_controller", "features_window"}
        assert idx["metadata"]["topology_family"] == "grid" and idx["metadata"]["split_group"] != f"seed={sid[1:]}"
        assert set(builder.read_table(rel, rid, "features_window")["scenario_id"]) == {rid}
    assert builder.read_index(rel, mapping["s1"])["metadata"]["split"] == "test"
    assert all(c.passed for c in va.validate_scenario(rel, rids[0]))
    camp = va.validate_campaign(rel).query("scope == 'campaign'").set_index("name")
    assert camp.loc["split_groups_whole", "passed"]
    # G0 cannot be released, and a leaky observable table is refused
    with pytest.raises(ValueError, match="G0"):
        builder.write_release(src, tmp_path / "r2", salt="s", views=("G0", "G1"))
    tables, spec = make_scenario(9)
    builder.write_dataset(tmp_path / "leaky", "s9",
                          {**tables, "g1_controller": tables["g1_controller"].assign(n_executed=0)}, spec)
    with pytest.raises(ValueError, match="n_executed"):
        builder.write_release(tmp_path / "leaky", tmp_path / "r3", salt="s")


# ---------------------------------------------------------------------------------------------
# Validator: scenario checks
# ---------------------------------------------------------------------------------------------
def test_good_scenario_passes_every_check(tmp_path):
    tables, spec = make_scenario(3)
    checks = va.validate_scenario(tables)
    assert all(c.passed for c in checks), checks
    builder.write_dataset(tmp_path, "s3", tables, spec)
    on_disk = by_name(va.validate_scenario(tmp_path, "s3"))
    assert all(c.passed for c in on_disk.values()) and "file_integrity" in on_disk
    assert all(c.passed for c in va.validate_scenario(builder.index_path(tmp_path, "s3")))
    # a partition directory of the scenario, or a root holding only it, is a scenario directory too
    part = builder.table_path(tmp_path, "s3", "g1_controller").parent
    assert [c.name for c in va.validate_scenario(part)] == list(on_disk)
    assert all(c.passed for c in va.validate_scenario(part))
    assert all(c.passed for c in va.validate_scenario(tmp_path))
    builder.write_dataset(tmp_path, "s4", *make_scenario(4))
    with pytest.raises(ValueError, match="2 scenarios"):
        va.validate_scenario(tmp_path)


def test_time_causality_requires_availability_and_g3_measures_each_pair_once():
    tables, _ = make_scenario(1)
    c = va.check_time_causality({"g1_controller": tables["g1_controller"].drop(columns="t_available_ps")})
    assert not c.passed and "no t_available_ps" in c.detail
    g3 = pd.DataFrame({"request_id": pd.array([7, 7], dtype="Int64"), "pair_id": [0, 1], "basis": ["XX", "ZZ"],
                       "t_event_ps": [10, 10], "t_available_ps": pd.array([20, 20], dtype="Int64")})
    c = va.check_single_measurement({"g3_measurement": g3})
    assert not c.passed and "request_id" in c.detail
    assert not va.check_single_measurement({"g3_measurement": g3.assign(request_id=[7, 8], pair_id=[0, 0])}).passed
    assert va.check_single_measurement({"g3_measurement": g3.assign(request_id=[7, 8])}).passed
    assert "single_measurement_per_pair" in by_name(va.validate_scenario({"g3_measurement": g3}))


def test_time_causality_check_fails_on_early_availability():
    tables, _ = make_scenario(1)
    g1 = tables["g1_controller"].copy()
    g1.loc[5, "t_available_ps"] = g1.loc[5, "t_event_ps"] - 1
    g1.loc[6, "t_available_ps"] = pd.NA  # unobserved row: skipped, not a violation
    c = va.check_time_causality({**tables, "g1_controller": g1})
    assert not c.passed and "1 rows" in c.detail
    assert va.check_time_causality({"g1_controller": tables["g1_controller"]}).passed


def test_ground_truth_columns_in_views_fail():
    tables, _ = make_scenario(1)
    leaky = tables["g1_controller"].assign(g0_executed=False)
    c = va.check_no_ground_truth({**tables, "g1_controller": leaky})
    assert not c.passed and "g0_executed" in c.detail
    feats = pd.DataFrame({"fail_rate": [0.1], "seed": [3]})
    assert not va.check_no_ground_truth({"features_window": feats}).passed
    # g0_ columns are fine in G0 and label tables
    assert va.check_no_ground_truth({"g0_events": tables["g0_events"],
                                     "labels_window": pd.DataFrame({"g0_x": [1]})}).passed
    # label columns (and names derived from them), truth-table columns, raw node names, G0_ in upper case
    for col in ("attack_active", "n_executed", "exposure", "attack_active_lag", "G0_executed", "t_on_ps",
                "node", "condition", "targets"):
        c = va.check_no_ground_truth({"g1_controller": tables["g1_controller"].assign(**{col: 1})})
        assert not c.passed and col in c.detail, col
        assert not va.check_no_ground_truth({"features_window": pd.DataFrame({"fail_rate": [0.1], col: [1]})}).passed
    assert va.check_no_ground_truth({"g1_controller": tables["g1_controller"].assign(scenario_id="s")}).passed


def test_truth_values_in_views_fail_whatever_the_column_name():
    tables, _ = make_scenario(5, onset=0.3, duration=0.4)
    assert va.check_truth_values(tables).passed
    assert "no_ground_truth_values_in_views" in by_name(va.validate_scenario(tables))
    g1, truth, lab = tables["g1_controller"], tables["g0_truth"], tables["labels_window"]
    att_uid, t_on = truth["node_uid"].iloc[0], int(truth["t_on_ps"].iloc[0])
    # names the deny list does not know: the attacker's uid, the epoch start, a copy of the window label
    for col, leaky in (("suspect_uid", g1.assign(suspect_uid=att_uid)), ("epoch_start", g1.assign(epoch_start=t_on))):
        assert va.check_no_ground_truth({**tables, "g1_controller": leaky}).passed
        c = va.check_truth_values({**tables, "g1_controller": leaky})
        assert not c.passed and col in c.detail, c.detail
    rng = np.random.default_rng(0)
    feats = pd.DataFrame({"window_id": lab["window_id"], "fail_rate": rng.random(N_WIN)})
    assert va.check_truth_values({**tables, "features_window": feats}).passed
    for active in (lab["attack_active"].astype(int), ~lab["attack_active"]):
        c = va.check_truth_values({**tables, "features_window": feats.assign(active=active.to_numpy())})
        assert not c.passed and "active = attack_active" in c.detail, c.detail
    # without G0 the screen cannot run; an epoch bound that is also a G0 event time is not evidence
    assert "skipped" in va.check_truth_values({"g1_controller": g1.assign(suspect_uid=att_uid)}).detail
    t_ev = int(tables["g0_events"]["t_ps"].iloc[0])
    clipped = truth.assign(t_on_ps=pd.array([t_ev] * len(truth), dtype="Int64"))
    assert va.check_truth_values({**tables, "g0_truth": clipped, "g1_controller": g1.assign(x=t_ev)}).passed


def test_release_refuses_paired_twins_and_value_leaks(tmp_path):
    src = tmp_path / "oracle"
    for i, cond in enumerate(("none", "abort", "operation_success")):   # one seed, three conditions: twins
        tables, spec = make_scenario(0)
        spec["attack"] = {"condition": cond}
        builder.write_dataset(src, f"t{i}", tables, spec)
    tables, spec = make_scenario(1)
    spec["attack"] = {"condition": "abort"}
    builder.write_dataset(src, "u0", tables, spec)
    with pytest.raises(ValueError, match="twin"):
        builder.write_release(src, tmp_path / "r0", salt="s")
    assert not builder.list_scenarios(tmp_path / "r0")
    one = builder.write_release(src, tmp_path / "r1", salt="s", twins="one")
    assert "u0" in one and len(one) == 2 and len({"t0", "t1", "t2"} & set(one)) == 1
    assert len(builder.write_release(src, tmp_path / "r2", salt="s", twins="allow")) == 4
    with pytest.raises(ValueError, match="twins policy"):
        builder.write_release(src, tmp_path / "r3", salt="s", twins="some")
    leaky = tmp_path / "leaky"
    tables, spec = make_scenario(2)
    uid = tables["g0_truth"]["node_uid"].iloc[0]
    builder.write_dataset(leaky, "s2", {**tables, "g1_controller": tables["g1_controller"].assign(who=uid)}, spec)
    with pytest.raises(ValueError, match="who"):
        builder.write_release(leaky, tmp_path / "r4", salt="s")


def test_actions_outside_schedule_or_at_honest_nodes_fail():
    tables, _ = make_scenario(2, onset=0.5, duration=0.2)
    assert va.check_actions_in_schedule(tables).passed
    ev = tables["g0_events"].copy()
    att_node = tables["g0_truth"]["node"].iloc[0]
    early = pd.DataFrame({"t_ps": [10], "kind": ["SWAP"], "request_id": [999], "node": [att_node],
                          "g0_executed": [True]})
    c = va.check_actions_in_schedule({**tables, "g0_events": pd.concat([ev, early], ignore_index=True)})
    assert not c.passed and "1/" in c.detail
    honest = [f"n{v}" for v in range(12) if f"n{v}" != att_node][0]
    t_in = int(tables["g0_truth"]["t_on_ps"].iloc[0]) + 1
    wrong = early.assign(node=honest, t_ps=t_in)
    assert not va.check_actions_in_schedule({**tables, "g0_events": pd.concat([ev, wrong])}).passed
    no_truth = {k: v for k, v in tables.items() if k != "g0_truth"}
    assert not va.check_actions_in_schedule(no_truth).passed
    # truth keyed by node_uid only is mapped back through the node map
    by_uid = {**tables, "g0_truth": tables["g0_truth"].drop(columns="node")}
    assert va.check_actions_in_schedule(by_uid).passed


def test_split_and_weight_columns_are_optional_but_checked_when_present():
    tables, _ = make_scenario(4)
    lab = tables["labels_window"]
    assert va.check_split_columns(tables).passed
    # the contracted producers (labels.window_labels, features.window_features) write no split columns
    bare = {"labels_window": lab.drop(columns=["split", "sampling_weight"]),
            "features_window": pd.DataFrame({"fail_rate": [0.2]})}
    c = va.check_split_columns(bare)
    assert c.passed and "per campaign" in c.detail
    assert not va.check_split_columns(bare, required=True).passed
    assert va.check_split_columns({"labels_window": lab.drop(columns="sampling_weight")}).passed
    mixed = lab.assign(split=["train"] * 10 + ["test"] * 10)
    c = va.check_split_columns({"labels_window": mixed})
    assert not c.passed and "one value per scenario" in c.detail
    assert not va.check_split_columns({"labels_window": lab.assign(sampling_weight=0.0)}).passed
    assert not va.check_split_columns({"labels_window": lab.assign(split="holdout")}).passed
    assert va.check_split_columns({"labels_window": lab.assign(split="ood_topology")}).passed


def test_tampered_file_fails_integrity(tmp_path):
    tables, spec = make_scenario(5)
    builder.write_dataset(tmp_path, "s5", tables, spec)
    p = builder.table_path(tmp_path, "s5", "g1_controller")
    df = pd.read_parquet(p)
    df.loc[0, "t_available_ps"] += 1
    df.to_parquet(p)
    c = by_name(va.validate_scenario(tmp_path, "s5"))["file_integrity"]
    assert not c.passed and "g1_controller" in c.detail


# ---------------------------------------------------------------------------------------------
# Validator: campaign checks
# ---------------------------------------------------------------------------------------------
def test_attacker_uid_and_permutation_checks():
    assert va.check_attacker_uids({"a": {"u01"}, "b": {"u03"}, "c": {"u01", "u02"}}).passed
    c = va.check_attacker_uids({"a": {"u01"}, "b": {"u01", "u03"}, "c": {"u01"}})
    assert not c.passed and "u01" in c.detail
    # only training scenarios count when splits are known
    splits = {"a": "train", "b": "train", "c": "test"}
    assert not va.check_attacker_uids({"a": {"u01"}, "b": {"u01"}, "c": {"u05"}}, splits).passed
    assert va.check_attacker_uids({"a": {"u01"}}).passed  # skipped
    same = {0: "u03", 1: "u00"}
    assert not va.check_uid_permutation({"a": same, "b": dict(same)}).passed
    assert not va.check_uid_permutation({"a": same, "b": {**same, 2: "u02"}}).passed  # larger graph, same map
    assert va.check_uid_permutation({"a": same, "b": {0: "u00", 1: "u03"}}).passed

    t1, _ = make_scenario(1, permute=False, attacker=4)
    t2, _ = make_scenario(2, permute=False, attacker=4)
    assert va.attacker_uids(t1) == {"u04"}
    assert not va.check_uid_permutation({"a": va.node_uid_map(t1), "b": va.node_uid_map(t2)}).passed


def test_uid_checks_flag_a_uid_that_is_predictive_without_being_constant():
    rng = np.random.default_rng(3)
    # u03 is the attacker in 9 of 10 attacked scenarios (12 nodes, one attacker): far above chance (1/12)
    sticky = {f"s{i}": {"u03"} for i in range(9)} | {"s9": {"u07"}}
    n12 = {s: 12 for s in sticky}
    assert not va.check_attacker_uids(sticky, n_nodes=n12).passed
    assert not va.check_attacker_uids(sticky).passed   # share rule without node counts
    fair = {f"s{i}": {f"u{int(rng.integers(12)):02d}"} for i in range(10)}
    assert va.check_attacker_uids(fair, n_nodes=n12).passed
    # 11 of 12 nodes keep their uid across 50 scenarios; only node 0 is redrawn
    maps = {}
    for i in range(50):
        m = {v: f"u{v:02d}" for v in range(1, 12)}
        m[0] = f"x{i:02d}"
        maps[f"s{i}"] = m
    c = va.check_uid_permutation(maps)
    assert not c.passed and "11/12" in c.detail
    random_maps = {f"s{i}": {v: f"u{int(p):02d}" for v, p in enumerate(rng.permutation(12))} for i in range(50)}
    assert va.check_uid_permutation(random_maps).passed


def test_metadata_leakage_detects_planted_leak_and_passes_on_noise():
    rng = np.random.default_rng(0)
    n_s, per = 40, 20
    frame = pd.DataFrame({"scenario_id": np.repeat([f"s{i}" for i in range(n_s)], per),
                          "label": rng.random(n_s * per) < 0.3})
    frame["noise"] = rng.normal(size=len(frame))
    frame["family"] = np.repeat(rng.choice(["grid", "ba", "er"], n_s), per)
    frame["leak"] = frame["label"].astype(float)
    ok = va.metadata_leakage_check(frame, "label", ["noise", "family"])
    assert ok.passed, ok.detail
    bad = va.metadata_leakage_check(frame, "label", ["noise", "leak"])
    assert not bad.passed and "AUC 1.000" in bad.detail
    assert va.metadata_leakage_check(frame.assign(label=False), "label", ["noise"]).passed  # skipped


def test_metadata_leakage_detects_a_non_monotone_time_prior():
    rng = np.random.default_rng(1)
    rows = []
    for i in range(40):
        t = (np.arange(N_WIN) + 1) / N_WIN
        attacked = i % 2 == 0
        rows.append(pd.DataFrame({"scenario_id": f"s{i}", "relative_time": t,
                                  "label": attacked & (t >= 0.3) & (t < 0.7),
                                  "noise": rng.normal(size=N_WIN)}))
    frame = pd.concat(rows, ignore_index=True)
    # attacks only mid-run: a model linear in relative_time sees nothing, the time bins see it
    c = va.metadata_leakage_check(frame, "label", ["relative_time"])
    assert not c.passed, c.detail
    assert va.metadata_leakage_check(frame, "label", ["relative_time"], time_bins=0).passed
    # a label independent of time still passes with the bins
    flat = frame.assign(label=rng.random(len(frame)) < 0.3)
    assert va.metadata_leakage_check(flat, "label", ["relative_time", "noise"]).passed


def test_metadata_leakage_is_calibrated_for_a_stationary_prior_and_few_groups():
    """The smoke design: per seed one stationary epoch shared by its 2 topologies x 3 conditions. With 2 seeds the
    band alone failed in 85% of Monte Carlo draws; this draw is one of them (AUC far outside the band)."""
    from qra.framework import attacks
    starts = np.arange(19) * 5 * 10**10

    def campaign(n_seeds, rng, model="stationary", onset=(0, 1)):
        rows = []
        for s in range(n_seeds):
            on, off = attacks.random_schedule(10**12, onset, (0.1, 0.5), rng, model=model)
            for fam in ("grid", "ba"):
                for cond in ("none", "abort", "operation_success"):
                    rows.append(pd.DataFrame({
                        "scenario_id": f"{s}{fam}{cond}", "split_group": f"seed={s}",
                        "relative_time": (starts + 10**11) / (starts[-1] + 10**11), "topology_family": fam,
                        "label": [cond != "none" and st < off and on < st + 10**11 for st in starts]}))
        return pd.concat(rows, ignore_index=True)

    feats = ["relative_time", "topology_family"]
    few = campaign(2, np.random.default_rng(7))
    old = va.metadata_leakage_check(few, "label", feats, group_col="split_group", n_permutations=0)
    new = va.metadata_leakage_check(few, "label", feats, group_col="split_group")
    assert not old.passed and new.passed and "inconclusive" in new.detail, (old.detail, new.detail)
    # enough groups and no time prior: the permutation test passes; every epoch at one time: it fails
    many = campaign(va.MIN_LEAK_GROUPS + 2, np.random.default_rng(3))
    c = va.metadata_leakage_check(many, "label", feats, group_col="split_group")
    assert c.passed and "inconclusive" not in c.detail, c.detail
    fixed = campaign(va.MIN_LEAK_GROUPS + 2, np.random.default_rng(3), model="onset_range", onset=(0.5, 0.5))
    c = va.metadata_leakage_check(fixed, "label", feats, group_col="split_group")
    assert not c.passed and "permutation null" in c.detail, c.detail


def test_split_groups_must_stay_in_one_split(tmp_path):
    c = va.check_split_groups({"a": "seed=0", "b": "seed=0", "c": "seed=1"}, {"a": "train", "b": "test", "c": "val"})
    assert not c.passed and "seed=0" in c.detail
    assert va.check_split_groups({"a": "seed=0", "b": "seed=0"}, {"a": "train", "b": "train"}).passed
    # sibling scenarios (same seed, other condition) in train and test fail the campaign
    for sid, cond, split in (("sc0", "abort", "train"), ("sc1", "operation_success", "test")):
        tables, spec = make_scenario(0, split=split)
        spec["attack"] = {"condition": cond}
        builder.write_dataset(tmp_path, sid, tables, spec)
    camp = va.validate_campaign(tmp_path).query("scope == 'campaign'").set_index("name")
    assert not camp.loc["split_groups_whole", "passed"], camp.loc["split_groups_whole", "detail"]
    # the leakage folds keep a split group whole: the frame says which group each window belongs to
    frame = va.leakage_frame(tmp_path)
    assert set(frame["split_group"]) == {"seed=0"}


def test_allowed_metadata_from_resolved_spec():
    spec = {"topology": {"family": "ba", "n": 24, "param": 2}, "traffic": {"rate_per_s": 500.0},
            "attack": {"condition": "abort"}, "seed": 3}
    assert va.allowed_metadata(spec) == {"topology_family": "ba", "n_nodes": 24, "load_per_s": 500.0}


def test_validate_campaign_good_and_fixed_onset_leak(tmp_path):
    good = tmp_path / "good"
    write_campaign(good)
    report = va.validate_campaign(good)
    assert list(report.columns) == ["scope", "name", "passed", "detail"]
    assert report["passed"].all(), report[~report["passed"]].to_string()
    camp = report[report["scope"] == "campaign"].set_index("name")
    assert set(camp.index) == {"attacker_uid_not_constant", "node_uid_permuted", "split_groups_whole",
                               "metadata_leakage"}
    assert "skipped" not in camp.loc["metadata_leakage", "detail"]

    # audit L1: the attack always starts at the middle of the scenario -> relative time reveals the label
    leaky = tmp_path / "leaky"
    write_campaign(leaky, n_scen=va.MIN_LEAK_GROUPS + 2, onset=0.5, duration=0.5)
    camp = va.validate_campaign(leaky).query("scope == 'campaign'").set_index("name")
    assert not camp.loc["metadata_leakage", "passed"], camp.loc["metadata_leakage", "detail"]

    # same attacker uid everywhere and no permutation
    fixed = tmp_path / "fixed"
    write_campaign(fixed, n_scen=4, permute=False, attacker=2)
    camp = va.validate_campaign(fixed).query("scope == 'campaign'").set_index("name")
    assert not camp.loc["attacker_uid_not_constant", "passed"] and not camp.loc["node_uid_permuted", "passed"]


def test_reproducibility_hook_compares_two_generations(tmp_path):
    for gen in ("g1", "g2", "g3"):
        tables, spec = make_scenario(9)
        if gen == "g3":
            tables["g1_controller"].loc[0, "t_available_ps"] += 1
        builder.write_dataset(tmp_path / gen, "s9", tables, spec)
    assert va.compare_generations(tmp_path / "g1", tmp_path / "g2", "s9").passed
    c = va.compare_generations(tmp_path / "g1", tmp_path / "g3", "s9")
    assert not c.passed and "g1_controller" in c.detail
    assert not va.compare_generations(tmp_path / "g1", tmp_path / "nope", "s9").passed
    rep = va.validate_campaign(tmp_path / "g1", reference_root=tmp_path / "g3")
    assert not rep.query("name == 'reproducible'")["passed"].all()


# ---------------------------------------------------------------------------------------------
# Statistics helpers
# ---------------------------------------------------------------------------------------------
def test_roc_auc_against_hand_computed_values():
    assert roc_auc([0, 0, 1, 1], [0.1, 0.4, 0.35, 0.8]) == pytest.approx(0.75)
    # ties count 1/2: pairs (0.5,0.5)=0.5, (0.5,0.2)=1, (0.9,0.5)=1, (0.9,0.2)=1 -> 3.5/4
    assert roc_auc([0, 1, 0, 1], [0.5, 0.5, 0.2, 0.9]) == pytest.approx(0.875)
    assert roc_auc([1, 1, 0, 0], [0.1, 0.2, 0.3, 0.4]) == 0.0
    assert roc_auc([True, False, True], [3, 3, 3]) == pytest.approx(0.5)
    assert np.isnan(roc_auc([1, 1], [0.1, 0.2]))
    with pytest.raises(ValueError):
        roc_auc([0, 2], [0.1, 0.2])


def test_logistic_regression_recovers_planted_coefficient_signs():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(4000, 3))
    y = rng.random(4000) < 1 / (1 + np.exp(-(0.3 + 1.5 * X[:, 0] - 2.0 * X[:, 1])))
    Z, mu, sd = standardize(X)
    m = fit_logistic(Z, y, l2=1e-3)
    assert m.converged and m.coef[0] > 0 and m.coef[1] < 0 and abs(m.coef[2]) < 0.15
    assert m.coef[0] * 1 / sd[0] == pytest.approx(1.5, abs=0.25)
    assert m.coef[1] / sd[1] == pytest.approx(-2.0, abs=0.3)
    p = predict_proba(m, Z)
    assert p.shape == (4000,) and roc_auc(y, p) > 0.8
    # a stronger penalty shrinks the coefficients
    assert np.abs(fit_logistic(Z, y, l2=10.0).coef).sum() < np.abs(m.coef).sum()


def test_standardize_folds_and_thresholds():
    Z, mu, sd = standardize(np.array([[1.0, 5.0], [3.0, 5.0]]))
    assert np.allclose(Z, [[-1, 0], [1, 0]]) and sd[1] == 1.0
    groups = np.repeat(["a", "b", "c", "d", "e"], 3)
    folds = group_folds(groups, k=5, seed=0)
    assert len(folds) == 5
    for tr, te in folds:
        assert not set(groups[tr]) & set(groups[te])
    assert sorted(np.concatenate([te for _, te in folds])) == list(range(15))
    y, s = [0, 0, 1, 1, 0], [0.1, 0.2, 0.8, 0.9, 0.85]
    thr = f1_threshold(y, s)
    assert thr == 0.8 and precision_recall(y, s, thr) == pytest.approx((2 / 3, 1.0, 0.8))
    assert f1_threshold([0, 0], [0.1, 0.2]) == float("inf")


# ---------------------------------------------------------------------------------------------
# Baselines
# ---------------------------------------------------------------------------------------------
def _streams(scenario: str, n_obs: int, p: float, rng, node="u01", src="u02", t0: int = 0) -> pd.DataFrame:
    return pd.DataFrame({"scenario_id": scenario, "node": node, "src": src,
                         "t_ps": t0 + np.arange(n_obs, dtype=np.int64) * 1000,
                         "x": (rng.random(n_obs) < p).astype(np.int8)})


def test_cusum_detects_planted_rate_change_with_estimated_honest_rate():
    rng = np.random.default_rng(5)
    train = pd.concat([_streams(f"tr{i}", 2000, 0.2, rng, node=f"u{i:02d}") for i in range(3)])
    p0 = bl.estimate_honest_rate(train, {"tr0", "tr1", "tr2"})
    assert p0 == pytest.approx(0.2, abs=0.02) and p0 != 0.2  # estimated from data, not a simulator parameter

    change_at = 600 * 1000
    attacked = pd.concat([_streams("att", 600, 0.2, rng), _streams("att", 300, 0.6, rng, t0=change_at),
                          _streams("att", 900, 0.2, rng, node="u07")])
    stationary = pd.concat([_streams("calm", 900, 0.2, rng), _streams("calm", 900, 0.2, rng, node="u07")])
    stats = bl.cusum_per_node_src(pd.concat([attacked, stationary]), p0, ratio=2.0)
    assert stats["s"].min() >= 0 and stats["p0"].iloc[0] == p0
    h = 10.0
    alarms = bl.alarm_times(stats, h)
    assert alarms["calm"] is None
    assert alarms["att"] is not None and change_at <= alarms["att"] < change_at + 150 * 1000
    hot = stats[(stats["scenario_id"] == "att") & (stats["node"] == "u01")]
    assert hot["s"].max() > 2 * h and stats[stats["node"] == "u07"]["s"].max() < h

    win = pd.DataFrame({"scenario_id": ["att", "att", "calm"], "t_decision_ps": [100_000, 800_000, 800_000]})
    sc = bl.cusum_window_scores(stats, win)
    assert sc[1] > h > sc[0] and sc[2] < h
    with pytest.raises(ValueError):
        bl.cusum_per_node_src(attacked, 0.5, p1=0.4)


def test_node_src_indicators_from_controller_view():
    g1 = pd.DataFrame({
        "scenario_id": "s", "kind": ["REQUEST_ISSUED", "SWAP", "SWAP", "REQUEST_ISSUED", "SWAP", "SWAP"],
        "request_id": pd.array([0, 0, 0, 1, 1, 2], dtype="Int64"),
        "node_uid": [None, "u03", "u04", None, "u03", "u05"],
        "src_uid": ["u01", None, None, "u02", None, None],
        "reported_success": pd.array([None, True, False, None, False, False], dtype="boolean"),
        "t_available_ps": pd.array([5, 30, 20, 40, 50, 60], dtype="Int64")})
    ind = bl.node_src_indicators(g1)
    # request 2 has no observed REQUEST_ISSUED (telemetry loss): its swap report cannot be attributed
    assert ind[["node", "src", "t_ps", "x"]].values.tolist() == [["u04", "u01", 20, 1], ["u03", "u01", 30, 0],
                                                                 ["u03", "u02", 50, 1]]


def test_node_src_indicator_waits_for_the_request_source():
    g1 = pd.DataFrame({
        "scenario_id": "s", "kind": ["SWAP", "SWAP", "REQUEST_ISSUED"],
        "request_id": pd.array([0, 0, 0], dtype="Int64"), "node_uid": ["u03", "u04", None],
        "src_uid": [None, None, "u01"], "reported_success": pd.array([False, False, None], dtype="boolean"),
        "t_available_ps": pd.array([100, 110, 900], dtype="Int64")})
    ind = bl.node_src_indicators(g1)
    assert ind["t_ps"].tolist() == [900, 900]   # the source is known only at 900
    stats = bl.cusum_per_node_src(ind, p0=0.2)
    sc = bl.cusum_window_scores(stats, pd.DataFrame({"scenario_id": ["s", "s"], "t_decision_ps": [200, 900]}))
    assert sc[0] == 0.0 and sc[1] > 0.0


def _window_dataset(n_scen: int = 40, seed: int = 0):
    rng = np.random.default_rng(seed)
    feats, labs, inds, onsets, split = [], [], [], {}, {}
    for i in range(n_scen):
        sid = f"s{i:02d}"
        split[sid] = ("train", "train", "val", "test")[i % 4]
        attacked = (i // 4) % 2 == 0  # every split gets attacked and attack-free scenarios
        on = int(rng.integers(5, 15)) if attacked else None
        for w in range(N_WIN):
            act = attacked and w >= on
            feats.append(dict(scenario_id=sid, window_id=w, fail_rate=rng.beta(2, 8) + (0.3 if act else 0.0),
                              n_requests=rng.poisson(20), latency_mean_ps=rng.normal(1e6, 1e5)))
            labs.append(dict(scenario_id=sid, window_id=w, t_start_ps=w * W_PS, t_decision_ps=(w + 1) * W_PS,
                             attack_active=act))
        if attacked:
            onsets[sid] = on * W_PS
        t = np.arange(400, dtype=np.int64) * (HORIZON // 400)
        p = np.where(attacked & (t >= (on or N_WIN) * W_PS), 0.6, 0.2)
        inds.append(pd.DataFrame({"scenario_id": sid, "node": f"u{i % 7:02d}", "src": "u99", "t_ps": t,
                                  "x": (rng.random(len(t)) < p).astype(np.int8)}))
    return pd.DataFrame(feats), pd.DataFrame(labs), pd.concat(inds, ignore_index=True), onsets, split


def test_evaluate_baselines_by_scenario_split():
    feats, labs, inds, onsets, split = _window_dataset()
    res = bl.evaluate(feats, labs, split, indicators=inds, onsets=onsets).set_index("model")
    assert list(res.index) == ["majority", "threshold_rate", "logistic_regression", "cusum_per_node_src"]
    assert (res["split"] == "test").all() and (res["n_scenarios"] == 10).all()
    assert res.loc["majority", "auc"] == pytest.approx(0.5)
    assert res.loc["threshold_rate", "auc"] > 0.85 and res.loc["logistic_regression", "auc"] > 0.85
    assert res.loc["threshold_rate", "recall"] > 0.5
    cs = res.loc["cusum_per_node_src"]
    assert cs["p0_hat"] == pytest.approx(0.2, abs=0.03) and cs["p1"] == pytest.approx(2 * cs["p0_hat"])
    assert cs["auc"] > 0.8 and cs["detection_rate"] >= 0.8
    assert 0 <= cs["median_delay_ps"] < 5 * W_PS and 0 <= cs["false_alarm_rate"] <= 1

    # split given as a column must be constant within a scenario
    lab_split = labs.assign(split=labs["scenario_id"].map(split))
    assert bl.evaluate(feats, lab_split, "split")["auc"].notna().any()
    lab_split.loc[0, "split"] = "test"
    with pytest.raises(ValueError, match="constant within a scenario"):
        bl.evaluate(feats, lab_split, "split")
    with pytest.raises(ValueError, match="without a split"):
        bl.evaluate(feats, labs, {k: v for k, v in split.items() if k != "s00"})
    with pytest.raises(ValueError, match="ground-truth"):
        bl.evaluate(feats.assign(g0_executed=1), labs, split)
    # label columns, names derived from them and G0_ in upper case are refused as inputs too
    act = feats.merge(labs[["scenario_id", "window_id", "attack_active"]], on=["scenario_id", "window_id"])
    for col, values in (("n_executed", act["attack_active"].astype(int)), ("G0_executed", 1),
                        ("attack_active_lag", act["attack_active"].astype(float))):
        with pytest.raises(ValueError, match=col):
            bl.evaluate(feats.assign(**{col: values}), labs, split)
    with pytest.raises(ValueError, match="n_executed"):
        bl.evaluate(feats.assign(n_executed=1), labs, split, feature_cols=["fail_rate", "n_executed"])
    with pytest.raises(ValueError, match="n_executed"):
        bl.threshold_rate("n_executed")
    # split groups: two scenarios of one group in train and test are refused
    groups = {s: f"seed={int(s[1:]) // 2}" for s in split}
    with pytest.raises(ValueError, match="split groups"):
        bl.evaluate(feats, labs, split, split_groups=groups)
    assert len(bl.evaluate(feats, labs, split, split_groups={s: s for s in split}))


def test_threshold_rate_fits_threshold_on_train_and_majority_is_constant():
    X = pd.DataFrame({"fail_rate": [0.1, 0.2, 0.7, 0.8, np.nan]})
    y = np.array([0, 0, 1, 1, 0])
    m = bl.threshold_rate("fail_rate").fit(X, y)
    assert m.threshold_ == 0.7 and m.predict(X).tolist() == [False, False, True, True, False]
    assert bl.find_rate_column(pd.DataFrame({"n": [1], "swap_fail_rate": [0.1]})) == "swap_fail_rate"
    assert np.unique(bl.majority().fit(X, y).score(X)).tolist() == [0.4]
