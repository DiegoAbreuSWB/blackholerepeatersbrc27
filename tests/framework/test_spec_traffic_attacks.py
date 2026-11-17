"""Frente C: campaign specs, traffic generation and attack set-up (qra.framework.spec/traffic/attacks)."""
import copy
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
import pytest

from qra.attacks.qbha import QBHAPolicy
from qra.framework import attacks, spec, traffic

ROOT = Path(__file__).resolve().parents[2]
MVP_IDEAL = ROOT / "configs" / "framework" / "mvp_ideal.yaml"
MVP_NV = ROOT / "configs" / "framework" / "mvp_nv.yaml"
MVP = MVP_IDEAL
SMOKE = ROOT / "configs" / "framework" / "smoke.yaml"


def _base() -> dict:
    return {
        "spec_version": 1,
        "campaign": "unit",
        "topology": {"family": "grid", "n": 12, "param": 0},
        "hardware": {"profile": "configs/ideal.yaml", "overrides": {"swap_success_prob": 0.8}},
        "traffic": {"model": "poisson", "n_requests": 50, "rate_per_s": 200, "window_ps": 10**10,
                    "pair_distribution": "uniform"},
        "attack": {"condition": "abort", "n_attackers": 1, "placement": "betweenness", "target_mode": "source",
                   "intensity": 0.5, "schedule": {"onset_frac": [0.1, 0.7], "duration_frac": [0.1, 0.5]}},
        "observation": {"controller": "center", "collection_delay_ps": [0, 10**10], "loss": [0, 0.01],
                        "g3_budget": 0.05},
        "seeds": 3,
        "signalling": "causal",
    }


# ---------------------------------------------------------------------------------------------
# spec: schema validation
# ---------------------------------------------------------------------------------------------
def test_shipped_configs_validate():
    for path in (MVP_IDEAL, MVP_NV, SMOKE):
        s = spec.load_spec(path)
        assert s["spec_version"] == 1
    spec.load_spec(_base())


@pytest.mark.parametrize("mutate", [
    lambda s: s.pop("seeds"),                                            # missing required block
    lambda s: s.update(spec_version=2),                                  # unknown version
    lambda s: s.update(campaign="bad name!"),
    lambda s: s["topology"].update(family="ring"),
    lambda s: s["topology"].update(extra=1),                             # no unknown fields
    lambda s: s["traffic"].update(model="burst"),
    lambda s: s["traffic"].update(window_ps=1.5),                        # *_ps must be integer
    lambda s: s["traffic"].update(window_ps="1e10"),                     # PyYAML reads 1e10 as a string
    lambda s: s["traffic"].update(rate_per_s=0),
    lambda s: s["traffic"].update(window=10**10),                        # unit-less name rejected
    lambda s: s["attack"].update(condition="teleport"),
    lambda s: s["attack"].update(intensity=1.5),
    lambda s: s["attack"].update(placement=["random", "random"]),         # duplicate levels
    lambda s: s["attack"]["schedule"].update(onset_frac=[0.1]),
    lambda s: s["observation"].update(loss=1.0),
    lambda s: s["observation"].update(controller="edge"),
    lambda s: s.update(seeds=0),
    lambda s: s.update(signalling="psychic"),
    lambda s: s["hardware"].update(profile="configs/ideal.json"),
    lambda s: s["attack"]["schedule"].update(model="burst"),
])
def test_schema_rejects_bad_specs(mutate):
    s = _base()
    mutate(s)
    with pytest.raises(spec.SpecError):
        spec.load_spec(s)


@pytest.mark.parametrize("mutate", [
    lambda s: s["topology"].update(n=13),                                # no 13-node grid shape
    lambda s: s["topology"].update(param=1),                             # grid param must be 0
    lambda s: s.update(topology={"family": "ba", "n": 12, "param": 12}),  # m >= n
    lambda s: s.update(topology={"family": "ba", "n": 12, "param": 1.5}),
    lambda s: s.update(topology={"family": "er", "n": 12, "param": 0}),
    lambda s: s["attack"].update(n_attackers=12),
    lambda s: s["attack"].update(n_attackers=0),                         # attack condition without attacker
    lambda s: s["attack"].update(condition="control_delay"),             # needs control_delay_ps > 0
    lambda s: s["attack"]["schedule"].update(onset_frac=[0.7, 0.1]),
])
def test_semantic_checks_reject_bad_specs(mutate):
    s = _base()
    mutate(s)
    with pytest.raises(spec.SpecError):
        spec.load_spec(s)


def test_semantic_checks_accept_good_variants():
    s = _base()
    s["attack"].update(condition=["none", "control_delay"], control_delay_ps=10**9, n_attackers=[0, 1])
    with pytest.raises(spec.SpecError):          # control_delay with n_attackers 0 is expanded and rejected
        spec.load_spec(s)
    s["attack"]["n_attackers"] = 2
    s["topology"] = [{"family": "ba", "n": 12, "param": 2}, {"family": "er", "n": 12, "param": 0.3}]
    assert len(spec.expand_campaign(s, resolve_hardware=False)) == 2 * 2 * 3


def test_load_spec_returns_copy():
    s = _base()
    out = spec.load_spec(s)
    out["traffic"]["n_requests"] = 1
    assert s["traffic"]["n_requests"] == 50


# ---------------------------------------------------------------------------------------------
# spec: expansion and identity
# ---------------------------------------------------------------------------------------------
def test_mvp_expands_to_240_distinct_scenarios():
    """mvp_ideal + mvp_nv: 2 topologies x 2 profiles x 3 conditions x 20 seeds, split by profile."""
    res = spec.expand_campaign(MVP_IDEAL, resolve_hardware=False) + spec.expand_campaign(MVP_NV, resolve_hardware=False)
    assert len(res) == 240
    ids = {spec.scenario_id(r) for r in res}
    assert len(ids) == 240
    cells = {(r["topology"]["family"], r["hardware"]["profile"], r["attack"]["condition"]) for r in res}
    assert len(cells) == 2 * 2 * 3
    assert sorted({r["seed"] for r in res}) == list(range(20))
    r = res[0]
    assert r["observation"]["collection_delay_ps"] == [0, 10**10] and r["observation"]["g3_budget"] == [0, 0.05]
    assert r["traffic"]["n_requests"] == 1000 and r["signalling"] == "causal"
    assert r["attack"]["placement"] == "betweenness" and r["attack"]["n_attackers"] == 1
    assert r["attack"]["target_mode"] == "source" and r["attack"]["intensity"] == 1.0
    # same mean load (rate x window = 2 concurrent reservations) in both arms
    for r in res:
        assert r["traffic"]["rate_per_s"] * r["traffic"]["window_ps"] / 1e12 == pytest.approx(2.0)


def test_mvp_hardware_resolution_if_profile_present():
    nv = ROOT / "configs" / "nv_phenom_v2.yaml"
    if not nv.exists():
        pytest.skip("configs/nv_phenom_v2.yaml not written yet (Frente A)")
    res = spec.expand_campaign(MVP_NV)
    assert len(res) == 120 and all("params" in r["hardware"] for r in res)
    assert {r["hardware"]["params"]["name"] for r in res} == {"nv_phenom_v2"}


def test_smoke_expands_to_12_with_resolved_hardware():
    res = spec.expand_campaign(SMOKE)
    assert len(res) == 12
    for r in res:
        assert r["hardware"]["params"]["swap_success_prob"] == 0.8
        assert r["hardware"]["params"]["name"] == "ideal"
        assert r["traffic"]["n_requests"] == 200
    assert len({spec.scenario_id(r) for r in res}) == 12


def test_expansion_order_and_seed_list():
    s = _base()
    s["seeds"] = [7, 3]
    s["attack"]["intensity"] = [0.25, 1.0]
    s["attack"]["schedule"]["onset_frac"] = [[0.1, 0.2], [0.5, 0.6]]
    res = spec.expand_campaign(s, resolve_hardware=False)
    got = [(r["attack"]["intensity"], tuple(r["attack"]["schedule"]["onset_frac"]), r["seed"]) for r in res]
    assert got == [(i, o, sd) for i in (0.25, 1.0) for o in ((0.1, 0.2), (0.5, 0.6)) for sd in (7, 3)]
    assert all(r["observation"]["g3_budget"] == [0.05] for r in res)   # scalar observation -> list


def test_scenario_id_stable_and_sensitive():
    res = spec.expand_campaign(_base(), resolve_hardware=False)
    r = res[0]
    sid = spec.scenario_id(r)
    assert len(sid) == 16 and int(sid, 16) >= 0
    assert spec.scenario_id(copy.deepcopy(r)) == sid
    assert spec.scenario_id(dict(reversed(list(r.items())))) == sid       # key order irrelevant
    again = spec.expand_campaign(_base(), resolve_hardware=False)
    assert [spec.scenario_id(x) for x in again] == [spec.scenario_id(x) for x in res]
    numeric = copy.deepcopy(r)
    numeric["traffic"]["rate_per_s"] = 200.0                               # 200 and 200.0 hash alike
    numeric["traffic"]["window_ps"] = np.int64(10**10)
    assert spec.scenario_id(numeric) == sid
    for path, value in ((("seed",), 1), (("attack", "intensity"), 0.5000001), (("traffic", "n_requests"), 51),
                        (("hardware", "overrides", "swap_success_prob"), 0.81), (("signalling",), "omniscient"),
                        (("attack", "schedule", "model"), "stationary")):
        m = copy.deepcopy(r)
        d = m
        for k in path[:-1]:
            d = d[k]
        d[path[-1]] = value
        assert spec.scenario_id(m) != sid, path
    # not part of the simulation: observation levels and campaign name
    for path, value in ((("observation", "loss"), [0, 0.1]), (("campaign",), "other")):
        m = copy.deepcopy(r)
        m[path[0]] = dict(m[path[0]], **{path[1]: value}) if len(path) == 2 else value
        assert spec.scenario_id(m) == sid, path


def test_scenario_id_is_a_simulation_key():
    """Same physics -> same id, whatever resolve_hardware, the campaign name or new default profile fields."""
    for path in (SMOKE, MVP_IDEAL, MVP_NV):
        if path == MVP_NV and not (ROOT / "configs" / "nv_phenom_v2.yaml").exists():
            continue
        lazy, full = spec.expand_campaign(path, resolve_hardware=False), spec.expand_campaign(path)
        assert [spec.scenario_id(r) for r in lazy] == [spec.scenario_id(r) for r in full]
    r = spec.expand_campaign(SMOKE)[0]
    sid = spec.scenario_id(r)
    renamed = spec.load_spec(SMOKE)
    renamed["campaign"] = "mvp"
    assert spec.scenario_id(spec.expand_campaign(renamed)[0]) == sid
    new_field = copy.deepcopy(r)
    new_field["hardware"]["params"]["optical_interfaces_per_node"] = None   # a field at its default value
    new_field["hardware"]["params"]["some_future_field"] = 1.5
    assert spec.scenario_id(new_field) != sid
    del new_field["hardware"]["params"]["some_future_field"]
    assert spec.scenario_id(new_field) == sid


def test_scenario_id_tracks_profile_content():
    a = spec.expand_campaign(SMOKE)[0]
    b = copy.deepcopy(a)
    b["hardware"]["params"]["gate_fidelity"] = 0.99
    assert spec.scenario_id(a) != spec.scenario_id(b)


def test_bad_hardware_override_is_reported():
    s = _base()
    s["hardware"]["overrides"] = {"no_such_field": 1}
    with pytest.raises(spec.SpecError):
        spec.expand_campaign(s)


def test_derive_seed_streams():
    r = spec.expand_campaign(_base(), resolve_hardware=False)
    seeds = {st: spec.derive_seed(r[0], st) for st in spec.STREAMS}
    assert len(set(seeds.values())) == len(spec.STREAMS)
    assert spec.derive_seed(r[0], "traffic") == seeds["traffic"]
    assert spec.derive_seed(r[1], "traffic") != seeds["traffic"]           # next seed
    other = copy.deepcopy(r[0])
    other["attack"]["condition"] = "none"                                  # paired scenario: same streams ...
    for st in set(spec.STREAMS) - set(spec.PER_SCENARIO_STREAMS):
        assert spec.derive_seed(other, st) == seeds[st], st
    for st in spec.PER_SCENARIO_STREAMS:                                   # ... except the export streams
        assert spec.derive_seed(other, st) != seeds[st], st
    assert spec.split_group(other) == spec.split_group(r[0]) != spec.split_group(r[1])
    with pytest.raises(ValueError):
        spec.derive_seed(r[0], "nope")


def test_paired_scenarios_get_distinct_node_uid_maps():
    """The CRN twins of one seed (other hardware / topology / condition) must not share the node -> uid map,
    or a test scenario's attacker uid is read off its training twin; they share a split group instead."""
    res = spec.expand_campaign(MVP_IDEAL, resolve_hardware=False) + spec.expand_campaign(MVP_NV, resolve_hardware=False)
    by_seed: dict[int, list] = {}
    for r in res:
        by_seed.setdefault(r["seed"], []).append(r)
    for seed, group in by_seed.items():
        perms = {tuple(np.random.default_rng(spec.derive_seed(r, "node_uid")).permutation(12)) for r in group}
        assert len(perms) == len(group) == 12, seed
        assert {spec.split_group(r) for r in group} == {f"seed={seed}"}


def test_observation_variants():
    r = spec.expand_campaign(MVP, resolve_hardware=False)[0]
    v = spec.observation_variants(r)
    assert len(v) == 8 and len({x["obs_id"] for x in v}) == 8                 # full factorial 2 x 2 x 2
    for x in v:
        assert all(not isinstance(x[k], list) for k in ("collection_delay_ps", "loss", "g3_budget"))
        assert x["controller"] == "center" and type(x["collection_delay_ps"]) is int
    assert {(x["collection_delay_ps"], x["loss"], x["g3_budget"]) for x in v} == \
        {(d, lo, b) for d in (0, 10**10) for lo in (0.0, 0.01) for b in (0.0, 0.05)}
    assert spec.observation_variants(copy.deepcopy(r)) == v


# ---------------------------------------------------------------------------------------------
# traffic
# ---------------------------------------------------------------------------------------------
def test_poisson_issue_times_deterministic_sorted_ints():
    a = traffic.poisson_issue_times(500, 200, np.random.default_rng(5), t0_ps=10**6)
    b = traffic.poisson_issue_times(500, 200, np.random.default_rng(5), t0_ps=10**6)
    c = traffic.poisson_issue_times(500, 200, np.random.default_rng(6), t0_ps=10**6)
    assert a == b and a != c
    assert len(a) == 500 and all(type(t) is int for t in a)
    assert a == sorted(a) and a[0] >= 10**6
    assert traffic.poisson_issue_times(0, 200, np.random.default_rng(0)) == []
    with pytest.raises(ValueError):
        traffic.poisson_issue_times(10, 0, np.random.default_rng(0))


def test_poisson_inter_arrival_mean_and_cv():
    rate = 200.0
    n = 20_000
    t = np.array(traffic.poisson_issue_times(n, rate, np.random.default_rng(11), t0_ps=0), dtype=float)
    gaps = np.diff(np.concatenate([[0.0], t]))
    mean_expected = 1e12 / rate
    # standard error of the mean of n exponentials = mean / sqrt(n); 5 sigma tolerance
    assert abs(gaps.mean() - mean_expected) < 5 * mean_expected / np.sqrt(n)
    assert abs(gaps.std() / gaps.mean() - 1.0) < 0.05                       # exponential: CV = 1


def test_issue_times_dispatch():
    tr = dict(model="poisson", n_requests=10, rate_per_s=100, window_ps=10**10, pair_distribution="uniform")
    assert len(traffic.issue_times(tr, np.random.default_rng(0))) == 10
    assert traffic.issue_times(dict(tr, model="sequential"), np.random.default_rng(0)) is None


def test_sample_pairs_deterministic_and_valid():
    g = nx.convert_node_labels_to_integers(nx.grid_2d_graph(3, 4), ordering="sorted")
    p1 = traffic.sample_pairs(g, 2000, np.random.default_rng(3), exclude_src=(5,))
    p2 = traffic.sample_pairs(g, 2000, np.random.default_rng(3), exclude_src=(5,))
    assert p1 == p2
    assert all(s != d and s != 5 and s in g and d in g for s, d in p1)
    srcs = np.bincount([s for s, _ in p1], minlength=12)
    assert srcs[5] == 0 and srcs[[v for v in range(12) if v != 5]].min() > 100   # uniform over 11 sources
    dsts = np.bincount([d for _, d in p1], minlength=12)
    assert dsts[5] > 100                                                     # excluded source may be a destination
    with pytest.raises(ValueError):
        traffic.sample_pairs(g, 1, np.random.default_rng(0), exclude_src=range(12))


def test_pairs_do_not_single_out_attackers():
    """Runner traffic: attackers issue requests too, so 'the node that never is a source' does not exist."""
    from qra.experiments.replication import make_graph
    hits = 0
    for r in spec.expand_campaign(SMOKE, resolve_hardware=False):
        t = r["topology"]
        g = make_graph(t["family"], t["n"], t["param"], spec.derive_seed(r, "topology"))
        rng_att = np.random.default_rng(spec.derive_seed(r, "attack"))
        att = attacks.place_attackers(g, 1, r["attack"]["placement"], rng_att)
        prs = traffic.pairs(r["traffic"], g, np.random.default_rng(spec.derive_seed(r, "traffic")))
        assert len(prs) == r["traffic"]["n_requests"] and all(s != d for s, d in prs)
        src = np.bincount([s for s, _ in prs], minlength=g.number_of_nodes())
        assert src.min() > 0                                                  # every node, attacker included
        hits += int(src[att[0]] == src.min())
    assert hits < 6                                                           # attacker not the least active
    with pytest.raises(ValueError):
        traffic.pairs(dict(r["traffic"], pair_distribution="gravity"), g, np.random.default_rng(0))


# ---------------------------------------------------------------------------------------------
# attacks
# ---------------------------------------------------------------------------------------------
def _star_path():
    """Star with centre 0 and leaves 1..4, plus a tail 4-5-6: unique top by degree (0) and betweenness."""
    g = nx.star_graph(4)
    g.add_edges_from([(4, 5), (5, 6)])
    return g


def test_place_attackers_by_degree_and_betweenness():
    g = _star_path()
    assert attacks.place_attackers(g, 1, "degree", np.random.default_rng(0)) == [0]
    bc = nx.betweenness_centrality(g)
    top2 = sorted(bc, key=bc.get, reverse=True)[:2]
    assert attacks.place_attackers(g, 2, "betweenness", np.random.default_rng(0)) == top2
    path = nx.path_graph(5)                                                   # centre of a path
    assert attacks.place_attackers(path, 1, "betweenness", np.random.default_rng(1)) == [2]
    grid = nx.convert_node_labels_to_integers(nx.grid_2d_graph(3, 4), ordering="sorted")
    central = attacks.place_attackers(grid, 1, "betweenness", np.random.default_rng(0))
    bc = nx.betweenness_centrality(grid)
    assert bc[central[0]] == max(bc.values())


def test_place_attackers_tie_break_is_seeded():
    cycle = nx.cycle_graph(8)                                                 # all scores tied
    picks = {tuple(attacks.place_attackers(cycle, 2, "degree", np.random.default_rng(s))) for s in range(20)}
    assert len(picks) > 1                                                     # ties broken randomly ...
    for s in range(5):                                                        # ... but deterministically
        assert (attacks.place_attackers(cycle, 2, "betweenness", np.random.default_rng(s))
                == attacks.place_attackers(cycle, 2, "betweenness", np.random.default_rng(s)))


def test_place_attackers_random_and_errors():
    g = nx.path_graph(10)
    a = attacks.place_attackers(g, 3, "random", np.random.default_rng(4))
    assert a == attacks.place_attackers(g, 3, "random", np.random.default_rng(4))
    assert len(set(a)) == 3 and all(type(v) is int and v in g for v in a)
    assert attacks.place_attackers(g, 0, "random", np.random.default_rng(4)) == []
    with pytest.raises(ValueError):
        attacks.place_attackers(g, 11, "random", np.random.default_rng(0))
    with pytest.raises(ValueError):
        attacks.place_attackers(g, 1, "cut_vertex", np.random.default_rng(0))


def test_choose_targets():
    g = nx.path_graph(6)
    att = [1, 3]
    t1 = attacks.choose_targets(g, att, "source", np.random.default_rng(9))
    assert t1 == attacks.choose_targets(g, att, "either", np.random.default_rng(9))   # mode does not change draw
    assert set(t1) == set(att) and all(v not in att and v in g for v in t1.values())
    seen = set()
    for s in range(50):
        seen |= set(attacks.choose_targets(g, att, "destination", np.random.default_rng(s)).values())
    assert seen == {0, 2, 4, 5}
    with pytest.raises(ValueError):
        attacks.choose_targets(g, att, "group", np.random.default_rng(0))


def test_random_schedule_bounds():
    dur = 5 * 10**12
    for s in range(200):
        t_on, t_off = attacks.random_schedule(dur, (0.1, 0.7), (0.1, 0.5), np.random.default_rng(s))
        assert type(t_on) is int and type(t_off) is int
        assert 0.1 * dur - 1 <= t_on <= 0.7 * dur + 1
        assert t_on <= t_off <= dur
        assert t_off - t_on <= 0.5 * dur + 1
    assert (attacks.random_schedule(dur, (0.1, 0.7), (0.1, 0.5), np.random.default_rng(3))
            == attacks.random_schedule(dur, (0.1, 0.7), (0.1, 0.5), np.random.default_rng(3)))
    t_on, t_off = attacks.random_schedule(100, (0.9, 0.9), (0.5, 0.5), np.random.default_rng(0), t0_ps=1000)
    assert (t_on, t_off) == (1090, 1100)                                      # clipped at t0 + duration
    with pytest.raises(ValueError):
        attacks.random_schedule(100, (0.7, 0.1), (0.1, 0.5), np.random.default_rng(0))
    with pytest.raises(ValueError):
        attacks.random_schedule(100, (0.1, 0.7), (0.1, 0.5), np.random.default_rng(0), model="burst")


def _activity_by_time(schedule: dict, n: int = 8_000, bins: int = 10) -> np.ndarray:
    """P(attack active at t) at ``bins`` bin centres of a run of length 1000, over ``n`` drawn episodes."""
    rng = np.random.default_rng(0)
    eps = np.array([attacks.random_schedule(1000, schedule["onset_frac"], schedule["duration_frac"], rng,
                                            model=schedule.get("model", "onset_range")) for _ in range(n)])
    t = (np.arange(bins) + 0.5) * 1000 / bins
    return ((eps[:, :1] <= t) & (t < eps[:, 1:])).mean(axis=0)


def test_stationary_schedule_has_flat_activity_prior():
    dur = 10**6
    for s in range(200):
        t_on, t_off = attacks.random_schedule(dur, (0, 1), (0.1, 0.5), np.random.default_rng(s), t0_ps=7,
                                              model="stationary")
        assert type(t_on) is int and 7 <= t_on <= t_off <= 7 + dur and t_off - t_on <= 0.5 * dur + 1
    flat = _activity_by_time({"onset_frac": [0, 1], "duration_frac": [0.1, 0.5], "model": "stationary"})
    expected = np.mean([x / (1 + x) for x in np.linspace(0.1, 0.5, 10_001)])   # E[l / (1 + l)]
    assert np.abs(flat - expected).max() < 0.02
    hump = _activity_by_time({"onset_frac": [0.1, 0.7], "duration_frac": [0.1, 0.5]})
    assert hump[0] == 0 and hump.max() - hump.min() > 0.2                      # onset_range: time-dependent


def test_shipped_campaigns_have_time_stationary_attack_prior():
    """docs/ids/01 leakage rule: attack activity must not be predictable from the window time alone."""
    for path in (MVP_IDEAL, MVP_NV, SMOKE):
        for sched in {spec.canonical_json(r["attack"]["schedule"]): r["attack"]["schedule"]
                      for r in spec.expand_campaign(path, resolve_hardware=False)}.values():
            act = _activity_by_time(sched)
            assert act.max() - act.min() < 0.03, (path.name, sched, act)


@pytest.mark.parametrize("condition,variant,report,mode", [
    ("abort", "abort", False, None),
    ("operation_success", "operation", True, None),
    ("operation_fail", "operation", False, None),
    ("control_drop", "control", False, "drop"),
    ("control_flip", "control", False, "flip"),
    ("control_delay", "control", False, "delay"),
])
@pytest.mark.parametrize("target_mode,role", [("source", "initiator"), ("destination", "responder"),
                                              ("either", "either")])
def test_policy_kwargs_mapping(condition, variant, report, mode, target_mode, role):
    kw = attacks.policy_kwargs(condition, 0.5, "n3", target_mode, seed=17, control_delay_ps=10**9)
    assert kw["variant"] == variant and kw["report_success"] is report
    assert kw["target_role"] == role and kw["targets"] == frozenset({"n3"}) and kw["targeted"] is True
    assert kw["intensity"] == 0.5 and kw["seed"] == 17
    if mode is not None:
        assert kw["control_mode"] == mode
    assert kw["control_delay_ps"] == (10**9 if condition == "control_delay" else 0)
    pol = QBHAPolicy(node="n1", **kw)                                         # accepted by the real policy
    assert pol.variant == variant and pol.target_role == role


def test_untargeted_mode_makes_every_swap_eligible_and_labels_follow():
    kw = attacks.policy_kwargs("abort", 1.0, "n3", "all", seed=1)
    assert kw["targeted"] is False and kw["target_role"] == "all"
    pol = QBHAPolicy(node="n1", **kw)
    assert pol.eligible(object())                      # no reservation needed: every swap is eligible
    assert attacks.policy_kwargs("abort", 1.0, "n3", "source")["targeted"] is True
    truth = attacks.truth_table([1], {1: 3}, "abort", "all", 1.0, 0, 10**12)
    assert truth.loc[0, "targeted"] == False and truth.loc[0, "target_role"] == "all"  # noqa: E712
    # a request through the attacker is exposed whatever its ends
    events = pd.DataFrame({"t_ps": [5], "kind": ["REQUEST_ISSUED"], "request_id": [0], "node": ["n0"],
                           "src": ["n0"], "dst": ["n2"], "route": ["0-1-2"]})
    from qra.framework import labels
    lab = labels.request_labels(events, truth)
    assert bool(lab.loc[0, "exposure"]) and bool(lab.loc[0, "exposure_in_epoch"])
    assert not bool(labels.request_labels(events, attacks.truth_table([1], {1: 3}, "abort", "source", 1.0, 0,
                                                                        10**12)).loc[0, "exposure"])
    assert "all" in spec.SPEC_SCHEMA["properties"]["attack"]["properties"]["target_mode"]["oneOf"][0]["enum"]


def test_policy_kwargs_none_and_errors():
    assert attacks.policy_kwargs("none", 0.5, "n3", "source") is None
    with pytest.raises(ValueError):
        attacks.policy_kwargs("teleport", 0.5, "n3", "source")
    with pytest.raises(ValueError):
        attacks.policy_kwargs("abort", 0.5, "n3", "group")
    with pytest.raises(ValueError):
        attacks.policy_kwargs("control_delay", 0.5, "n3", "source")           # missing delay
    with pytest.raises(TypeError):
        attacks.policy_kwargs("abort", 0.5, 3, "source")
    assert set(attacks.CONDITIONS) >= set(spec.SPEC_SCHEMA["properties"]["attack"]["properties"]["condition"]
                                          ["oneOf"][0]["enum"])


def test_truth_table():
    tt = attacks.truth_table([4, 7], {4: 1, 7: 2}, "abort", "destination", 0.5, 100, 900,
                             node_uid={4: "u4", 7: "u7", 1: "u1"}, scenario_id="abc")
    assert list(tt.columns) == list(attacks.TRUTH_COLUMNS) and len(tt) == 2
    row = tt.iloc[0]
    assert (row.node, row.node_name, row.node_uid, row.target, row.target_name, row.target_uid) == \
        (4, "n4", "u4", 1, "n1", "u1")
    assert row.target_role == "responder" and row.variant == "abort" and bool(row.is_attacker)
    assert (row.t_on_ps, row.t_off_ps, row.scenario_id) == (100, 900, "abc")
    assert pd.isna(tt.iloc[1].target_uid)                                     # no uid known for target 2
    empty = attacks.truth_table([4], {4: 1}, "none", "source", 0.5, 0, 0)
    assert len(empty) == 0 and list(empty.columns) == list(attacks.TRUTH_COLUMNS)


def test_truth_table_schema_is_condition_independent():
    """The empty table of a 'none' scenario and an attacked one share one Parquet schema (no null columns)."""
    import pyarrow as pa
    node_map = pd.DataFrame({"view": "G0", "node": ["n1", "n4"], "graph_node": [1, 4], "node_uid": ["u07", "u02"]})
    full = attacks.truth_table([4], {4: 1}, "abort", "source", 0.5, 10, 20, node_uid=node_map, scenario_id="s")
    none = attacks.truth_table([], {}, "none", "source", 0.5, 10, 20)
    assert (full.node_uid.iloc[0], full.target_uid.iloc[0]) == ("u02", "u07")    # exporter node_map accepted
    schema = [pa.Schema.from_pandas(df, preserve_index=False).remove_metadata() for df in (full, none)]
    assert schema[0].equals(schema[1])
    assert not any(pa.types.is_null(f.type) for f in schema[1])
    assert schema[1].field("node").type == pa.int64() and schema[1].field("is_attacker").type == pa.bool_()


def test_end_to_end_setup_is_deterministic_per_scenario():
    """Same resolved scenario -> same attackers, targets, schedule and traffic (via derived seeds)."""
    from qra.experiments.replication import make_graph

    def build(r):
        t = r["topology"]
        g = make_graph(t["family"], t["n"], t["param"], spec.derive_seed(r, "topology"))
        rng_att = np.random.default_rng(spec.derive_seed(r, "attack"))
        att = attacks.place_attackers(g, r["attack"]["n_attackers"], r["attack"]["placement"], rng_att)
        tg = attacks.choose_targets(g, att, r["attack"]["target_mode"], rng_att)
        rng_tr = np.random.default_rng(spec.derive_seed(r, "traffic"))
        times = traffic.issue_times(r["traffic"], rng_tr, t0_ps=10**6)
        pairs = traffic.pairs(r["traffic"], g, rng_tr)
        sched = attacks.random_schedule(times[-1], r["attack"]["schedule"]["onset_frac"],
                                        r["attack"]["schedule"]["duration_frac"],
                                        np.random.default_rng(spec.derive_seed(r, "schedule")),
                                        model=r["attack"]["schedule"].get("model", "onset_range"))
        return att, tg, times, pairs, sched

    res = spec.expand_campaign(SMOKE)
    assert build(res[0]) == build(copy.deepcopy(res[0]))
    by_cond = {r["attack"]["condition"]: r for r in res if r["topology"]["family"] == "ba" and r["seed"] == 1}
    assert build(by_cond["none"]) == build(by_cond["abort"])                  # paired across conditions
