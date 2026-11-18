"""Scenarios of the SBRC closed-loop campaign (docs/sbrc/02_protocol.md): build, run, write, resume.

A campaign YAML gives ``base`` (every field of a scenario), ``levels`` (factor -> list, crossed), ``arms`` (list of
partial scenarios, crossed with the levels) and ``seeds``. :func:`expand` returns resolved scenarios; the scenario id
is the SHA-256 of its canonical JSON (16 hex), so the same scenario has the same id in every campaign.

Pairing. Every random stream is :func:`qra.framework.spec.derive_seed` of the scenario seed alone: scenarios with
the same seed share topology instance, attacker placement, target, traffic (pairs and Poisson instants), attack
schedule, physical seeds and verification draws, whatever their NV level, attack variant, target mode or control
mode. A response arm is therefore identical to its monitor twin until the controller first changes a route; after
that, the physical random streams are consumed differently (expected divergence, documented).

Outputs per scenario (``<root>/scenario=<sid>/``): ``requests.parquet`` (ground truth per request), ``received.parquet``
(the controller's received messages, enough to replay its decisions), ``messages.parquet`` (every control message),
``epochs.parquet`` / ``actions.parquet`` (decisions), ``rules.json``, ``episode.json`` (ground-truth episode),
``scenario.json`` (resolved spec, derived quantities, run statistics, content key). ``scenario.json`` is written last;
a scenario is reused when its key is current and every listed file has its recorded SHA-256.
"""
from __future__ import annotations

import copy
import hashlib
import itertools
import json
import os
import time
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from ..experiments.sequence_net import RunSpec
from ..framework import attacks, runner, topologies, traffic
from ..metrics import provenance
from ..physical.params import load_profile
from ..routing.hops import HopRouting
from .channel import ChannelConfig
from .plane import ControlConfig, run_controlled
from .policy import PolicyConfig

PS = 10**12
CAMPAIGN_VERSION = 1
FILES = ("requests.parquet", "received.parquet", "messages.parquet", "epochs.parquet", "actions.parquet",
         "rules.json", "episode.json")


# ---------------------------------------------------------------------------------------------
# Campaign expansion
# ---------------------------------------------------------------------------------------------
def _merge(a: dict, b: dict) -> dict:
    out = copy.deepcopy(a)
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _set_path(d: dict, path: str, value) -> None:
    keys = path.split(".")
    for k in keys[:-1]:
        d = d.setdefault(k, {})
    d[keys[-1]] = value


def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)


def scenario_id(sc: dict) -> str:
    core = {k: v for k, v in sc.items() if k not in ("campaign", "description", "split")}
    return hashlib.sha256(canonical(core).encode()).hexdigest()[:16]


def load_campaign(path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def expand(camp: dict, thresholds: dict | None = None) -> list[dict]:
    """Resolved scenarios of a campaign: base x levels x arms x seeds (+ the thresholds of their group)."""
    levels = camp.get("levels") or {}
    names = sorted(levels)
    out = []
    for combo in itertools.product(*(levels[n] for n in names)):
        for arm in camp["arms"]:
            for seed in camp["seeds"]:
                sc = _merge(camp["base"], arm)
                for n, v in zip(names, combo):
                    _set_path(sc, n, v)
                sc["seed"] = int(seed)
                sc["campaign"] = camp["campaign"]
                if "split" in camp:
                    sc["split"] = camp["split"]
                if sc["control"].get("thresholds") == "calibrated":
                    key = threshold_key(sc)
                    if thresholds is None or key not in thresholds:
                        raise KeyError(f"no calibrated thresholds for {key}")
                    sc["control"]["thresholds"] = thresholds[key]
                out.append(sc)
    return out


def threshold_key(sc: dict) -> str:
    """Calibration group: topology family, NV failure level, exposure arm (traffic) and view."""
    tr = sc["traffic"]
    expo = f"share{float(tr['target_share']):.4f}_{tr.get('target_dest', 'uniform')}"
    b = float(sc["control"].get("budget", 0.2))
    if abs(b - 0.2) > 1e-12:          # the parity statistic depends on the verification budget
        expo += f"_b{b:.2f}"
    return f"{sc['topology']['family']}|pfail{float(sc['p_fail']):.2f}|{expo}|{sc['control']['view']}"


# ---------------------------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------------------------
def _seed(sc: dict, stream: str) -> int:
    """Seed of one random stream: SeedSequence([seed, crc32(stream)]), the formula of
    :func:`qra.framework.spec.derive_seed` for its seed-only streams (so ``traffic``, ``attack``, ``schedule``,
    ``topology``, ``policy``, ``simulation`` and ``benign`` equal the benchmark's for the same seed), extended to the
    closed-loop streams ``verify`` and ``control_channel``."""
    ss = np.random.SeedSequence([int(sc["seed"]), zlib.crc32(stream.encode("ascii"))])
    return int(ss.generate_state(1)[0])


def hardware(sc: dict):
    hw = load_profile(sc["profile"])
    over = dict(sc.get("profile_overrides") or {})
    over["swap_success_prob"] = 1.0 - float(sc["p_fail"])
    return hw.with_(**over)


def build(sc: dict) -> dict:
    """Everything drawn before the simulation (paired across arms of one seed)."""
    topo, att, tr = sc["topology"], sc["attack"], sc["traffic"]
    hw = hardware(sc)
    graph = topologies.make_bench_graph(topo["family"], int(topo["n"]), topo.get("param", 0), _seed(sc, "topology"))
    rng_att = np.random.default_rng(_seed(sc, "attack"))
    attackers = attacks.place_attackers(graph, 1, att.get("placement", "relay"), rng_att,
                                        fixed=att.get("attacker_node"))
    targets = attacks.choose_targets(graph, attackers, "source", rng_att, fixed=att.get("target_node"),
                                     choice=att.get("target_choice", "relayed"))
    a = attackers[0]
    target = targets[a]
    rng_tr = np.random.default_rng(_seed(sc, "traffic"))
    times = traffic.issue_times(dict(model="poisson", n_requests=int(tr["n_requests"]),
                                     rate_per_s=float(tr["rate_per_s"])), rng_tr, t0_ps=runner.ISSUE_T0_PS)
    dest_sets = {topologies.R1R2_SOURCE: topologies.R1R2_DESTINATIONS} if topo["family"] == "r1r2" else None
    if tr.get("target_dest", "uniform") == "via_attacker":
        dests = topologies.destinations_via(graph, target, a)
        if not dests:
            raise ValueError(f"no route from target {target} crosses attacker {a}")
        dest_sets = {target: dests}
    pairs = traffic.pairs(dict(pair_distribution="hot_target", n_requests=int(tr["n_requests"]),
                               target_share=float(tr["target_share"])), graph, rng_tr, target=target,
                          dest_sets=dest_sets)
    horizon = int(times[-1])
    sch = att["schedule"]
    t_on, t_off = attacks.random_schedule(horizon, sch["onset_frac"], sch["duration_frac"],
                                          np.random.default_rng(_seed(sc, "schedule")), model=sch["model"])
    hop = HopRouting(graph)
    planned = [hop.route(s, d) for s, d in pairs]
    cond = att["condition"]
    matched = runner.matched_benign_prob(pairs, planned, times, int(t_on), int(t_off), a, target, 1.0)
    intensity = att.get("intensity", 1.0)
    q = matched if intensity == "matched" else float(intensity)
    policies, benign = {}, []
    if cond in attacks.CONDITION_POLICY:
        policies[a] = attacks.policy_kwargs(cond, q, f"n{target}", att.get("target_mode", "source"),
                                            seed=runner._seed_of(_seed(sc, "policy"), a))
    elif cond in attacks.BENIGN_CONDITIONS:
        benign = [dict(node=a, kind=attacks.BENIGN_CONDITIONS[cond], prob=matched if att.get("benign_prob",
                       "matched") == "matched" else float(att["benign_prob"]), t_on_ps=int(t_on), t_off_ps=int(t_off),
                       seed=_seed(sc, "benign"))]
    run = RunSpec(graph, hw, pairs, seed=_seed(sc, "simulation"), policies=policies,
                  window_ps=int(tr["window_ps"]), signalling="causal", issue_times_ps=times,
                  attack_start_ps=int(t_on), attack_end_ps=int(t_off), record_events=False, benign_faults=benign)
    targeted = att.get("target_mode", "source") != "all"
    return dict(graph=graph, hw=hw, attacker=a, target=target, pairs=pairs, times=times, horizon_ps=horizon,
                t_on_ps=int(t_on), t_off_ps=int(t_off), planned=planned, run_spec=run, intensity_used=q,
                matched_prob=matched, benign_prob=benign[0]["prob"] if benign else None, targeted=targeted)


def control_config(sc: dict, setup: dict) -> ControlConfig:
    c = sc["control"]
    mode = c["mode"]
    pol = PolicyConfig(mode=mode, view=c.get("view", "full"), thresholds={k: float(v) for k, v in c["thresholds"].items()},
                       window_ps=int(c.get("window_s", 60) * PS), step_ps=int(c.get("step_s", 1) * PS),
                       diagnose=bool(c.get("diagnose", True)), diag_max_requests=int(c.get("diag_max_requests", 30)),
                       diag_max_ps=int(c.get("diag_max_s", 120) * PS),
                       incident_timeout_ps=int(c.get("incident_timeout_s", 240) * PS),
                       verify_hold_ps=int(c.get("verify_hold_s", 120) * PS), max_rules=int(c.get("max_rules", 3)))
    ch = c.get("channel") or {}
    chan = ChannelConfig(collection_ps=int(float(ch.get("collection_ms", 10)) * 10**9),
                         command_ps=int(float(ch.get("command_ms", 1)) * 10**9),
                         jitter_ps=int(float(ch.get("jitter_ms", 0)) * 10**9), loss=float(ch.get("loss", 0.0)),
                         duplicate=float(ch.get("duplicate", 0.0)), seed=_seed(sc, "control_channel"))
    oracle = None
    if mode == "oracle":
        cond = sc["attack"]["condition"]
        scope = setup["target"] if (setup["targeted"] and cond in attacks.CONDITION_POLICY) else "all"
        oracle = dict(node=setup["attacker"], scope=scope, t_ps=setup["t_on_ps"])
    attackers = (setup["attacker"],) if sc["attack"]["condition"] in attacks.CONDITION_POLICY else ()
    return ControlConfig(policy=pol, channel=chan, budget=float(c.get("budget", 0.2)),
                         verify_seed=_seed(sc, "verify"), install_ps=int(float(c.get("install_ms", 1)) * 10**9),
                         report_policy=sc["attack"].get("report_policy", "honest"), attackers=attackers, oracle=oracle)


# ---------------------------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------------------------
def _path_list(p):
    return [int(x) for x in p.split("-")] if isinstance(p, str) and p else None


def request_table(ctrl, plane, setup) -> pd.DataFrame:
    """Ground truth per request: outcome, routes (default, requested, reserved), verification, delivered state."""
    rq = pd.DataFrame(ctrl.results()).rename(columns={"rid": "request_id"})
    meta = pd.DataFrame.from_dict(plane.meta, orient="index")
    meta.index.name = "request_id"
    rq = rq.join(meta, on="request_id")
    a = setup["attacker"]
    rq["default_route"] = ["-".join(map(str, r)) if isinstance(r, list) else None for r in rq["default_route"]]
    rq["default_crosses_attacker"] = [a in (_path_list(r) or [])[1:-1] for r in rq["default_route"]]
    rq["path_crosses_attacker"] = [a in (_path_list(p) or [])[1:-1] for p in rq["path"]]
    rq["route_crosses_attacker"] = [a in (_path_list(p) or [])[1:-1] for p in rq["route"]]
    rq["designated"] = rq["designated"].fillna(False).astype(bool)
    rq["verify_consumed"] = rq["verify_consumed"].fillna(False).astype(bool)
    succ = rq["outcome"] == "SUCCESS"
    rq["app_available"] = succ & ~rq["designated"]
    keep = [c for c in rq.columns if c not in ("stats",)]
    out = rq[keep].copy()
    for c in out.columns:
        if out[c].dtype == object:
            out[c] = [None if v is None or (isinstance(v, float) and np.isnan(v)) else str(v) for v in out[c]]
    return out


def received_table(plane) -> pd.DataFrame:
    rows = [dict(seq=m["seq"], msg_id=m["msg_id"], kind=m["kind"], sender=str(m["sender"]), t_sent=m["t_sent"],
                 t_arrival=m["t_arrival"], payload=json.dumps(m["payload"], sort_keys=True, default=_jsonable))
            for m in plane.received]
    return pd.DataFrame(rows, columns=["seq", "msg_id", "kind", "sender", "t_sent", "t_arrival", "payload"])


def _uniform_objects(df: pd.DataFrame) -> pd.DataFrame:
    """Object columns mixing types (e.g. a rule scope that is a node or "all") are written as text (None kept)."""
    df = df.copy()
    for c in df.columns:
        if df[c].dtype == object:
            types = {type(v) for v in df[c] if v is not None and not (isinstance(v, float) and np.isnan(v))}
            if len(types) > 1 or (types and not types <= {str}):
                df[c] = [None if v is None or (isinstance(v, float) and np.isnan(v)) else str(v) for v in df[c]]
    return df


def _jsonable(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (set, frozenset, tuple)):
        return list(o)
    return str(o)


def load_received(path) -> list[dict]:
    df = pd.read_parquet(path)
    out = []
    for r in df.itertuples(index=False):
        p = json.loads(r.payload)
        for k in ("requested_route", "confirmed_path"):
            if k in p and p[k] is not None:
                p[k] = [int(x) for x in p[k]]
        out.append(dict(seq=int(r.seq), msg_id=int(r.msg_id), kind=r.kind, payload=p, t_arrival=int(r.t_arrival)))
    return out


def episode_record(sc: dict, setup: dict, ctrl, plane) -> dict:
    """Ground-truth episode: schedule, first opportunity / action (on the protected flow), counts and exposure."""
    att = sc["attack"]
    cond = att["condition"]
    kind = "none" if cond == "none" else ("benign" if cond in attacks.BENIGN_CONDITIONS else "attack")
    a, tgt = setup["attacker"], setup["target"]
    first_opp = first_act = None
    n_opp = n_act = 0
    if kind == "attack":
        for rec in ctrl.swap_log:
            if rec["node"] != f"n{a}" or not rec.get("eligible"):
                continue
            n_opp += 1
            first_opp = rec["t_ps"] if first_opp is None else first_opp
            if rec.get("triggered"):
                n_act += 1
                first_act = rec["t_ps"] if first_act is None else first_act
    elif kind == "benign":
        for rec in ctrl.benign_log:
            n_opp += 1
            first_opp = rec["t_ps"] if first_opp is None else first_opp
            if rec["hit"]:
                n_act += 1
                first_act = rec["t_ps"] if first_act is None else first_act
    in_ep = exposed = 0
    for (s, _d), route, t in zip(setup["pairs"], setup["planned"], setup["times"]):
        if setup["t_on_ps"] <= t < setup["t_off_ps"]:
            in_ep += 1
            if a in (route or [])[1:-1] and (kind != "attack" or not setup["targeted"] or s == tgt):
                exposed += 1
    return dict(scenario_id=scenario_id(sc), kind=kind, condition=cond, attacker=a, target=tgt,
                targeted=bool(setup["targeted"]), intensity=float(setup["intensity_used"]),
                matched_prob=float(setup["matched_prob"]), benign_prob=setup["benign_prob"],
                t_on_ps=setup["t_on_ps"], t_off_ps=setup["t_off_ps"], horizon_ps=setup["horizon_ps"],
                t_first_opportunity_ps=first_opp, t_first_action_ps=first_act, n_opportunities=n_opp, n_actions=n_act,
                n_requests_in_episode=in_ep, n_requests_exposed_planned=exposed,
                n_reports_suppressed=len(plane.suppressed), controller_node=plane.c_node)


def rules_record(plane) -> dict:
    return dict(rules=[_clean(r) for r in plane.rules.values()], diags=[_clean(d) for d in plane.diags.values()],
                would_send=plane.would_send, n_duplicates=plane.store.n_duplicates,
                incidents=[dict(iid=i.iid, t_alarm=i.t_alarm, lo=i.lo, state=i.state, t_diag=i.t_diag,
                                diag=list(i.diag) if i.diag else None, t_rule=i.t_rule, rules=i.rules, reason=i.reason)
                           for i in plane.policy.incidents])


def _clean(d: dict) -> dict:
    return json.loads(json.dumps(d, default=_jsonable))


# ---------------------------------------------------------------------------------------------
# Run + write
# ---------------------------------------------------------------------------------------------
def key_of(sc: dict) -> str:
    payload = canonical({"scenario": {k: v for k, v in sc.items() if k not in ("campaign", "description", "split")},
                         "version": CAMPAIGN_VERSION, "src": provenance._source_hash_cached(),
                         "packages": provenance.package_versions()})
    return hashlib.sha256(payload.encode()).hexdigest()


def is_done(root, sc: dict, key: str | None = None) -> bool:
    d = Path(root) / f"scenario={scenario_id(sc)}"
    meta = d / "scenario.json"
    if not meta.exists():
        return False
    try:
        m = json.loads(meta.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return False
    if m.get("key") != (key or key_of(sc)):
        return False
    return all((d / f).exists() and provenance.file_sha256(d / f) == h for f, h in m.get("files", {}).items())


def run_scenario(sc: dict, root, reuse: bool = True) -> dict:
    t0 = time.perf_counter()
    sid = scenario_id(sc)
    out = Path(root) / f"scenario={sid}"
    key = key_of(sc)
    if reuse and is_done(root, sc, key):
        return dict(scenario_id=sid, status="cached")
    setup = build(sc)
    cfg = control_config(sc, setup)
    t1 = time.perf_counter()
    ctrl, plane = run_controlled(setup["run_spec"], cfg)
    sim_s = time.perf_counter() - t1
    out.mkdir(parents=True, exist_ok=True)
    tables = {"requests.parquet": request_table(ctrl, plane, setup), "received.parquet": received_table(plane),
              "messages.parquet": pd.DataFrame(plane.channel.log),
              "epochs.parquet": pd.DataFrame(plane.policy.epochs), "actions.parquet": pd.DataFrame(plane.policy.actions)}
    files = {}
    for name, df in tables.items():
        df = _uniform_objects(df)
        tmp = out / (name + ".tmp")
        df.to_parquet(tmp, index=False)
        os.replace(tmp, out / name)
        files[name] = provenance.file_sha256(out / name)
    for name, obj in (("rules.json", rules_record(plane)), ("episode.json", episode_record(sc, setup, ctrl, plane))):
        tmp = out / (name + ".tmp")
        tmp.write_text(json.dumps(obj, indent=1, sort_keys=True, default=_jsonable), encoding="utf-8")
        os.replace(tmp, out / name)
        files[name] = provenance.file_sha256(out / name)
    outcomes = tables["requests.parquet"]["outcome"].value_counts().to_dict()
    meta = dict(scenario_id=sid, key=key, scenario=sc, files=files, sim_wall_s=sim_s,
                wall_s=time.perf_counter() - t0, sim_events=int(ctrl.tl.run_counter), outcomes=outcomes,
                derived=dict(attacker=setup["attacker"], target=setup["target"], t_on_ps=setup["t_on_ps"],
                             t_off_ps=setup["t_off_ps"], intensity_used=setup["intensity_used"],
                             matched_prob=setup["matched_prob"], controller_node=plane.c_node),
                generator_src_sha256=provenance._source_hash_cached(), packages=provenance.package_versions())
    tmp = out / "scenario.json.tmp"
    tmp.write_text(json.dumps(meta, indent=1, sort_keys=True, default=_jsonable), encoding="utf-8")
    os.replace(tmp, out / "scenario.json")
    return dict(scenario_id=sid, status="ok", wall_s=meta["wall_s"], sim_wall_s=sim_s, outcomes=outcomes)
