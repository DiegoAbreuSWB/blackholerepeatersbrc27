"""Exporter of observable views (Front C): leakage, causality, loss, id permutation, G3 sampling, determinism."""
from __future__ import annotations

import io
import re

import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.framework import builder, validator
from qra.framework.exporter import BASES, export_views, level_tables, observation_levels
from qra.framework.spec import ROOT, expand_campaign

L_KM = 2.0
HOP_PS = 10_000_000  # 2 km / 2e8 m/s = 10 us
CORR = (0.8, -0.6, 0.9)  # <XX>, <YY>, <ZZ> of every delivered pair in the synthetic log
VIEWS = ("g1_controller", "g2_node", "g3_measurement")


def synthetic_log(graph: nx.Graph, n_requests: int, seed: int = 0) -> pd.DataFrame:
    """Event log following the G0 contract: a request per slot along the shortest path, swaps at the interior,
    a delivery and an outcome for every approved request (some fail a swap and are not delivered)."""
    rng = np.random.default_rng(seed)
    nodes = sorted(graph.nodes)
    rows: list[dict] = []
    for rid in range(n_requests):
        t0 = rid * 1_000_000_000
        s, d = (int(x) for x in rng.choice(nodes, size=2, replace=False))
        path = nx.shortest_path(graph, s, d)
        rows.append(dict(t_ps=t0, kind="REQUEST_ISSUED", request_id=rid, node=f"n{s}", peer=f"n{d}",
                         src=f"n{s}", dst=f"n{d}", route="-".join(map(str, path))))
        approved = rng.random() < 0.9
        rows.append(dict(t_ps=t0 + 1_000, kind="RSVP_RESULT", request_id=rid, node=f"n{s}", approved=approved))
        if not approved:
            rows.append(dict(t_ps=t0 + 2_000, kind="OUTCOME_KNOWN", request_id=rid, node=f"n{s}",
                             outcome="REJECTED", latency_ps=2_000, g0_outcome_true="REJECTED"))
            continue
        t = t0 + 10_000
        for a, b in zip(path, path[1:]):
            t += 500
            rows.append(dict(t_ps=t, kind="EG_HERALD", request_id=rid, node=f"n{a}", peer=f"n{b}",
                             n_attempts=int(rng.integers(1, 50)), label_fidelity=0.9))
        ok = True
        for k, r in enumerate(path[1:-1], start=1):
            t += 700
            nat = bool(rng.random() < 0.85)
            rows.append(dict(t_ps=t, kind="SWAP", request_id=rid, node=f"n{r}", peer=f"n{path[-1]}",
                             reported_success=nat, meas_bits="01" if nat else None, g0_natural_success=nat,
                             g0_decided=False, g0_executed=False, g0_stage=None))
            rows.append(dict(t_ps=t + 300, kind="SWAP_RESULT_RECEIVED", request_id=rid, node=f"n{path[-1]}",
                             peer=f"n{r}", reported_success=nat))
            ok = ok and nat
        if ok:
            rows.append(dict(t_ps=t + 1_000, kind="DELIVERY", request_id=rid, node=f"n{s}", peer=f"n{d}",
                             label_fidelity=0.85, g0_f_phi_plus=0.88, g0_concurrence=0.8,
                             g0_correlators=",".join(map(str, CORR))))
        outcome = "SUCCESS" if ok else "FAIL_SWAP"
        rows.append(dict(t_ps=t + 5_000, kind="OUTCOME_KNOWN", request_id=rid, node=f"n{s}", outcome=outcome,
                         latency_ps=t + 5_000 - t0, g0_outcome_true=outcome))
    return pd.DataFrame(rows)


@pytest.fixture(scope="module")
def graph() -> nx.Graph:
    return nx.convert_node_labels_to_integers(nx.grid_2d_graph(3, 4))


@pytest.fixture(scope="module")
def events(graph) -> pd.DataFrame:
    return synthetic_log(graph, 2000)


def run(graph, events, seed=0, **obs):
    scenario = {"graph": graph, "link_length_km": L_KM}
    return export_views(events, scenario, {"controller": "n5", **obs}, np.random.default_rng(seed))


def uid_to_node(out) -> dict:
    return dict(zip(out["g0_node_map"]["node_uid"], out["g0_node_map"]["graph_node"]))


def test_views_carry_no_ground_truth_and_no_simulator_names(graph, events):
    out = run(graph, events, loss=0.2, g3_budget=0.5, collection_delay_ps=123)
    for name in VIEWS:
        df = out[name]
        assert not df.empty
        assert not [c for c in df.columns if c.startswith("g0_")], name
        assert {"t_event_ps", "t_available_ps", "observer", "source", "trust", "kind", "view"} <= set(df.columns)
        for col in ("source", "node_uid", "peer_uid", "src_uid", "dst_uid"):
            if col in df.columns:
                vals = df[col].dropna()
                assert vals.map(lambda v: re.fullmatch(r"u\d{2}", v) is not None).all(), (name, col)
        text = df.astype(str).to_csv()
        assert not re.search(r"\bn\d+\b", text), name  # simulator node names never leak
        df.to_parquet(io.BytesIO())  # Parquet-serialisable as is
    assert "node_uid" in out["g0_node_map"].columns and "graph_node" in out["g0_node_map"].columns
    routes = out["g1_controller"]["route_uids"].dropna()
    assert routes.map(lambda r: all(re.fullmatch(r"u\d{2}", p) for p in r.split("-"))).all()


def test_available_time_is_causal_and_equals_propagation_plus_collection(graph, events):
    delay_c = 777_000
    out = run(graph, events, loss=0.0, g3_budget=0.4, collection_delay_ps=delay_c)
    hops = nx.single_source_shortest_path_length(graph, 5)
    u2n = uid_to_node(out)
    g1 = out["g1_controller"]
    assert len(g1) == events["kind"].isin(["REQUEST_ISSUED", "RSVP_RESULT", "SWAP", "OUTCOME_KNOWN"]).sum()
    exp = g1["t_event_ps"] + g1["source"].map(lambda u: hops[u2n[u]] * HOP_PS) + delay_c
    assert (g1["t_available_ps"] == exp).all()
    assert (g1["t_available_ps"] >= g1["t_event_ps"]).all()
    assert g1["t_available_ps"].is_monotonic_increasing
    swaps = g1[g1["kind"] == "SWAP"]
    assert (swaps["source"] == swaps["node_uid"]).all() and (swaps["trust"] == "possibly_compromised").all()
    assert (g1.loc[g1["kind"] != "SWAP", "trust"] == "trusted").all()
    g2 = out["g2_node"]
    assert (g2["t_available_ps"] == g2["t_event_ps"]).all()
    assert (g2["observer"] == "node:" + g2["node_uid"]).all()
    # G3: ordered by the source once the outcome is known, measured when the order reaches the destination,
    # available after the destination's bit reaches the controller plus the collection delay
    g3 = out["g3_measurement"]
    assert len(g3) > 100
    req = events[events["kind"] == "REQUEST_ISSUED"].set_index("request_id")
    ok = events[(events["kind"] == "OUTCOME_KNOWN") & (events["outcome"] == "SUCCESS")].set_index("request_id")
    rid = g3["request_id"].astype(int)
    src = rid.map(req["src"]).str[1:].astype(int)
    dst = rid.map(req["dst"]).str[1:].astype(int)
    span = [nx.shortest_path_length(graph, s, d) * HOP_PS for s, d in zip(src, dst)]
    exp_meas = rid.map(ok["t_ps"]) + span
    assert (g3["t_measured_ps"] == exp_meas).all() and (g3["t_event_ps"] == exp_meas).all()
    assert (g3["t_available_ps"] == exp_meas + dst.map(lambda d: hops[d] * HOP_PS) + delay_c).all()
    assert (g3["source"].map(u2n) == src).all()
    # never available before the G1 outcome row of its request (nor its REQUEST_ISSUED row)
    oc = g1[g1["kind"] == "OUTCOME_KNOWN"].set_index("request_id")["t_available_ps"]
    assert (g3["t_available_ps"] >= rid.map(oc)).all()


def test_center_controller_and_defaults(graph, events):
    out = export_views(events, {"graph": graph, "link_length_km": L_KM}, {"controller": "center"},
                       np.random.default_rng(1))
    center = min(nx.center(graph))
    hops = nx.single_source_shortest_path_length(graph, center)
    u2n = uid_to_node(out)
    g1 = out["g1_controller"]
    assert (g1["t_available_ps"] == g1["t_event_ps"] + g1["source"].map(lambda u: hops[u2n[u]] * HOP_PS)).all()
    assert out["g3_measurement"].empty and out["g0_loss_log"].empty  # loss and budget default to 0
    assert not g1.loc[g1["kind"] == "OUTCOME_KNOWN", "consumed_by_measurement"].any()


def test_loss_rate_and_loss_log_kept_out_of_view(graph, events):
    loss = 0.3
    out = run(graph, events, loss=loss)
    g1, lost = out["g1_controller"], out["g0_loss_log"]
    n = len(g1) + len(lost)
    assert n == events["kind"].isin(["REQUEST_ISSUED", "RSVP_RESULT", "SWAP", "OUTCOME_KNOWN"]).sum()
    rate = len(lost) / n
    assert abs(rate - loss) < 4 * np.sqrt(loss * (1 - loss) / n)
    assert (lost["view"] == "G0").all() and (lost["missing_reason"] == "telemetry_loss").all()
    key = ["kind", "request_id", "t_event_ps", "node_uid"]
    assert g1[key].merge(lost[key], how="inner").empty
    # G2 (node-local) is not subject to the telemetry loss
    assert len(out["g2_node"]) == len(run(graph, events, loss=0.0)["g2_node"])


def test_node_permutation_is_a_bijection_and_changes_with_seed(graph, events):
    maps = []
    for seed in range(8):
        nm = run(graph, events.head(50), seed=seed)["g0_node_map"]
        assert len(nm) == graph.number_of_nodes()
        assert nm["node_uid"].is_unique and set(nm["graph_node"]) == set(graph.nodes)
        assert set(nm["node_uid"]) == {f"u{i:02d}" for i in range(graph.number_of_nodes())}
        assert (nm["view"] == "G0").all()
        maps.append(tuple(nm.sort_values("graph_node")["node_uid"]))
    assert len(set(maps)) == len(maps)


def test_g3_measures_each_pair_at_most_once_with_budget(graph, events):
    budget = 0.3
    out = run(graph, events, g3_budget=budget)
    g3 = out["g3_measurement"]
    n_del = (events["kind"] == "DELIVERY").sum()
    assert g3["pair_id"].is_unique and g3["request_id"].is_unique
    assert (g3["cost_pairs"] == 1).all() and set(g3["basis"]) <= set(BASES)
    assert abs(len(g3) / n_del - budget) < 4 * np.sqrt(budget * (1 - budget) / n_del)
    # a pair logged twice (e.g. once per endpoint) is still one pair: measured at most once
    dup = pd.concat([events, events[events["kind"] == "DELIVERY"]], ignore_index=True)
    g3d = export_views(dup, {"graph": graph, "link_length_km": L_KM}, {"controller": "n5", "g3_budget": 1.0},
                       np.random.default_rng(3))["g3_measurement"]
    assert len(g3d) == n_del and g3d["request_id"].is_unique


def test_g3_parity_frequency_matches_correlator(graph, events):
    g3 = run(graph, events, g3_budget=1.0)["g3_measurement"]
    assert set(g3["outcome_parity"].unique()) <= {-1, 1}
    for i, basis in enumerate(BASES):
        sub = g3[g3["basis"] == basis]
        assert len(sub) > 200
        p_exp = (1 + CORR[i]) / 2
        p_obs = (sub["outcome_parity"] == 1).mean()
        assert abs(p_obs - p_exp) < 4 * np.sqrt(p_exp * (1 - p_exp) / len(sub)) + 1e-9, basis


def test_consumed_pairs_flagged_on_outcome(graph, events):
    out = run(graph, events, g3_budget=0.5)
    g1, g3 = out["g1_controller"], out["g3_measurement"]
    oc = g1[g1["kind"] == "OUTCOME_KNOWN"]
    measured = set(g3["request_id"])
    assert (oc["consumed_by_measurement"] == oc["request_id"].isin(measured)).all()
    assert oc.loc[oc["consumed_by_measurement"], "outcome"].eq("SUCCESS").all()
    assert g1.loc[g1["kind"] != "OUTCOME_KNOWN", "consumed_by_measurement"].isna().all()
    user_success = (oc["outcome"] == "SUCCESS") & ~oc["consumed_by_measurement"]
    assert user_success.sum() == (oc["outcome"] == "SUCCESS").sum() - len(measured)


def test_g2_local_records(graph, events):
    g2 = run(graph, events)["g2_node"]
    n_herald = (events["kind"] == "EG_HERALD").sum()
    her = g2[g2["kind"] == "EG_HERALD"]
    assert len(her) == 2 * n_herald and her["n_attempts"].notna().all()  # one record at each endpoint
    rec = g2[g2["kind"] == "SWAP_RESULT_RECEIVED"]
    assert len(rec) == (events["kind"] == "SWAP_RESULT_RECEIVED").sum()
    assert (rec["source"] == rec["peer_uid"]).all() and (rec["trust"] == "possibly_compromised").all()
    sw = g2[g2["kind"] == "SWAP"]
    assert len(sw) == (events["kind"] == "SWAP").sum() and (sw["trust"] == "local").all()
    assert set(g2["kind"]) == {"EG_HERALD", "SWAP", "SWAP_RESULT_RECEIVED"}


def test_deterministic_for_fixed_rng(graph, events):
    obs = dict(loss=0.25, g3_budget=0.4, collection_delay_ps=1000)
    a, b = run(graph, events, seed=11, **obs), run(graph, events, seed=11, **obs)
    for key in (*VIEWS, "g0_node_map", "g0_loss_log"):
        pd.testing.assert_frame_equal(a[key], b[key])
    c = run(graph, events, seed=12, **obs)
    assert not a["g3_measurement"].equals(c["g3_measurement"])
    assert not a["g0_node_map"].equals(c["g0_node_map"])


def test_input_validation(graph, events):
    with pytest.raises(ValueError):
        run(graph, events, loss=1.5)
    bad = events.head(5).copy()
    bad.loc[0, "node"] = "n999"
    with pytest.raises(KeyError):
        run(graph, bad)


def test_tables_named_for_builder_and_validator(graph, events, tmp_path):
    out = run(graph, events.head(300), loss=0.2, g3_budget=0.5)
    assert set(out) == {*VIEWS, "g0_node_map", "g0_loss_log"}
    assert {builder.view_of(name) for name in out} == {"G0", "G1", "G2", "G3"}
    builder.write_dataset(tmp_path, "s0", out, {"seed": 0})
    assert set(builder.read_scenario(tmp_path, "s0")) == set(out)
    assert all(c.passed for c in validator.validate_scenario(out))
    umap = validator.node_uid_map(out)
    assert umap and umap == dict(zip(out["g0_node_map"]["graph_node"], out["g0_node_map"]["node_uid"]))


def test_resolved_spec_and_observation_levels(graph, events, tmp_path):
    resolved = expand_campaign(ROOT / "configs" / "framework" / "smoke.yaml")[0]
    obs_block = resolved["observation"]
    with pytest.raises(TypeError, match="observation_levels"):
        export_views(events.head(100), {**resolved, "graph": graph}, obs_block, 0)
    with pytest.raises(KeyError, match="graph"):
        export_views(events.head(100), resolved, {}, 0)
    levels = observation_levels(obs_block)
    assert len(levels) == 8 and len({tag for tag, _ in levels}) == 8
    assert ("d10000000000_l0.01_b0.05", {"controller": "center", "collection_delay_ps": 10_000_000_000,
                                         "loss": 0.01, "g3_budget": 0.05}) in levels
    tables = {}
    for tag, obs in levels:
        out = export_views(events.head(300), {**resolved, "graph": graph}, obs, 5)
        g1 = out["g1_controller"]   # link length taken from the resolved hardware params (1 km = 5 us/hop)
        lag = g1["t_available_ps"] - g1["t_event_ps"] - obs["collection_delay_ps"]
        assert (lag % 5_000_000 == 0).all() and lag.max() > 0
        tables.update(level_tables(out, tag))
    assert len(tables) == 1 + 4 * len(levels)  # one shared node map
    builder.write_dataset(tmp_path, "s0", tables, resolved)
    assert set(builder.read_scenario(tmp_path, "s0")) == set(tables)


def test_observation_levels_share_random_numbers(graph, events):
    ev = events.head(2000)
    base = dict(loss=0.5, collection_delay_ps=0)
    lo, hi = run(graph, ev, seed=7, g3_budget=0.05, **base), run(graph, ev, seed=7, g3_budget=0.5, **base)
    drop = ["consumed_by_measurement"]
    pd.testing.assert_frame_equal(lo["g1_controller"].drop(columns=drop), hi["g1_controller"].drop(columns=drop))
    pd.testing.assert_frame_equal(lo["g0_node_map"], hi["g0_node_map"])
    key = ["request_id", "basis", "outcome_parity", "t_measured_ps"]
    m_lo, m_hi = (pd.concat([o["g3_measurement"][key], o["g0_loss_log"].query("lost_from == 'G3'")[key]])
                  for o in (lo, hi))
    assert len(m_lo) > 0 and len(m_lo.merge(m_hi)) == len(m_lo)   # nested: same pairs, same draws
    # loss levels: a larger loss drops a superset of the G1 rows; the G3 sample does not move
    l1, l3 = run(graph, ev, seed=7, g3_budget=0.3, loss=0.1), run(graph, ev, seed=7, g3_budget=0.3, loss=0.3)
    k1 = ["kind", "request_id", "t_event_ps", "node_uid"]
    g1_lost = [o["g0_loss_log"].query("lost_from == 'G1'")[k1] for o in (l1, l3)]
    assert len(g1_lost[0].merge(g1_lost[1])) == len(g1_lost[0]) < len(g1_lost[1])
    oc = [o["g1_controller"].query("kind == 'OUTCOME_KNOWN'") for o in (l1, l3)]
    consumed = [set(o.loc[o["consumed_by_measurement"], "request_id"]) for o in oc]
    assert consumed[1] <= consumed[0]
    # an external uid map (e.g. the one given to attacks.truth_table) replaces the drawn permutation
    uid = {v: f"u{(v * 5) % 12:02d}" for v in graph.nodes}
    out = export_views(ev.head(200), {"graph": graph, "link_length_km": L_KM}, {"controller": "n5"}, 1,
                       node_uid=uid)
    assert dict(zip(out["g0_node_map"]["graph_node"], out["g0_node_map"]["node_uid"])) == uid
    with pytest.raises(ValueError):
        export_views(ev.head(5), {"graph": graph, "link_length_km": L_KM}, {}, 1, node_uid={0: "u00"})


def _path_log(delivery_rows: list[dict], outcome: str = "SUCCESS", t_outcome: int = 1_000_000_000,
              rid: int = 0, t0: int = 0) -> list[dict]:
    """Request n0 -> n4 on the path 0-1-2-3-4 with the given DELIVERY rows and observed outcome."""
    return [dict(t_ps=t0, kind="REQUEST_ISSUED", request_id=rid, node="n0", peer="n4", src="n0", dst="n4",
                 route="0-1-2-3-4"),
            dict(t_ps=t0 + 1000, kind="RSVP_RESULT", request_id=rid, node="n0", approved=True),
            *[{"kind": "DELIVERY", "request_id": rid, "peer": "n4", "g0_correlators": "1,-1,1", **d}
              for d in delivery_rows],
            dict(t_ps=t0 + t_outcome, kind="OUTCOME_KNOWN", request_id=rid, node="n0", outcome=outcome,
                 latency_ps=t_outcome, g0_outcome_true="SUCCESS")]


def test_g3_waits_for_both_endpoints_and_collection_delay():
    graph = nx.path_graph(5)
    ev = pd.DataFrame(_path_log([dict(t_ps=5_000_000, node="n0")], t_outcome=45_000_000))
    delay_c = 50_000_000
    out = export_views(ev, {"graph": graph, "link_length_km": L_KM},
                       {"controller": "n0", "g3_budget": 1.0, "collection_delay_ps": delay_c}, 0)
    g1, g3 = out["g1_controller"], out["g3_measurement"]
    assert len(g3) == 1
    t_meas = 45_000_000 + 4 * HOP_PS             # the order reaches n4 four hops away
    assert g3["t_measured_ps"].iloc[0] == g3["t_event_ps"].iloc[0] == t_meas
    assert g3["t_available_ps"].iloc[0] == t_meas + 4 * HOP_PS + delay_c   # n4's bit back to n0
    assert g3["t_available_ps"].iloc[0] >= g1["t_available_ps"].max()


def test_one_measurement_per_request_whatever_the_delivery_rows():
    graph = nx.path_graph(5)
    ev = pd.DataFrame(_path_log([dict(t_ps=5_000_000, node="n0"), dict(t_ps=5_000_001, node="n4", peer="n0")]))
    for seed in range(20):
        g3 = export_views(ev, {"graph": graph, "link_length_km": L_KM}, {"controller": "n0", "g3_budget": 1.0},
                          seed)["g3_measurement"]
        assert len(g3) == 1 and g3["pair_id"].tolist() == [0]


def test_measurement_selection_uses_the_observed_outcome_only():
    graph = nx.path_graph(5)
    rows = []
    # even rids: delivered but observed TIMEOUT; odd rids: delivered and observed SUCCESS
    for rid in range(400):
        rows += _path_log([dict(t_ps=rid * 10**10 + 5_000_000, node="n0")],
                          outcome="SUCCESS" if rid % 2 else "TIMEOUT", rid=rid, t0=rid * 10**10)
    # observed SUCCESS without any DELIVERY row (no pair in the memories): measured, parity uniform
    for rid in range(400, 800):
        rows += _path_log([], rid=rid, t0=rid * 10**10)
    ev = pd.DataFrame(rows)
    out = export_views(ev, {"graph": graph, "link_length_km": L_KM}, {"controller": "n0", "g3_budget": 0.5}, 3)
    g1, g3 = out["g1_controller"], out["g3_measurement"]
    oc = g1[g1["kind"] == "OUTCOME_KNOWN"].set_index("request_id")
    assert not oc.loc[oc["outcome"] != "SUCCESS", "consumed_by_measurement"].any()
    assert set(g3["request_id"]) == set(oc.index[oc["consumed_by_measurement"]])
    assert not (g3["request_id"].lt(400) & g3["request_id"].mod(2).eq(0)).any()
    assert sorted(g3["pair_id"]) == list(range(len(g3)))          # no gap reveals an unmeasured delivery
    delivered = g3[g3["request_id"] < 400]
    assert (delivered["outcome_parity"] == delivered["basis"].map({"XX": 1, "YY": -1, "ZZ": 1})).all()
    empty = g3[g3["request_id"] >= 400]
    assert len(empty) > 100 and abs((empty["outcome_parity"] == 1).mean() - 0.5) < 4 * np.sqrt(0.25 / len(empty))


def test_missing_correlators_and_g3_loss():
    graph = nx.path_graph(5)
    bad = pd.DataFrame(_path_log([dict(t_ps=5_000_000, node="n0")]))
    bad["g0_correlators"] = None
    scen = {"graph": graph, "link_length_km": L_KM}
    with pytest.raises(ValueError, match="g0_correlators"):
        export_views(bad, scen, {"controller": "n0", "g3_budget": 1.0}, 0)
    export_views(bad, scen, {"controller": "n0"}, 0)       # no G3 service: correlators unused
    rows = []
    for rid in range(400):
        rows += _path_log([dict(t_ps=rid * 10**10 + 5_000_000, node="n0")], rid=rid, t0=rid * 10**10)
    out = export_views(pd.DataFrame(rows), scen, {"controller": "n0", "g3_budget": 1.0, "loss": 0.3}, 0)
    g3, lost = out["g3_measurement"], out["g0_loss_log"]
    lost3 = lost[lost["lost_from"] == "G3"]
    assert len(g3) + len(lost3) == 400 and abs(len(lost3) / 400 - 0.3) < 4 * np.sqrt(0.21 / 400)
    assert (lost3["view"] == "G0").all() and (lost3["missing_reason"] == "telemetry_loss").all()
    oc = out["g1_controller"].query("kind == 'OUTCOME_KNOWN'")
    assert oc["consumed_by_measurement"].all()             # a lost report still consumed its pair
    lost.to_parquet(io.BytesIO())                           # Parquet-serialisable with G1 and G3 rows


def test_unfilled_untyped_columns_get_the_canonical_string_schema():
    """MVP regression: a loss log holding only G1 rows left the G3-only columns (basis, measurer) as all-NaN
    float64 (Arrow double), which clashed with the string schema of scenarios that also lost G3 samples."""
    import pyarrow as pa

    from qra.framework import builder, exporter
    g1_only = [{"view": "G0", "lost_from": "G1", "missing_reason": "telemetry_loss", "kind": "SWAP",
                "t_event_ps": 5}]
    with_g3 = g1_only + [{"view": "G0", "lost_from": "G3", "missing_reason": "telemetry_loss", "kind": "MEASUREMENT",
                          "t_event_ps": 7, "measurer": "endpoints", "basis": "XX", "pair_id": 1, "cost_pairs": 1,
                          "outcome_parity": 1, "t_measured_ps": 7}]
    a = builder._arrow(exporter._frame(g1_only, exporter.LOSS_COLUMNS, nullable=True))
    b = builder._arrow(exporter._frame(with_g3, exporter.LOSS_COLUMNS, nullable=True))
    for col in ("basis", "measurer"):
        assert a.schema.field(col).type == b.schema.field(col).type == pa.string()
    assert builder._types(a.schema) == builder._types(b.schema)
