"""Scenario runner: one resolved scenario spec -> simulation -> G0 tables, views, labels and features on disk.

:func:`run_scenario` is the integration point of docs/ids/07 (Frente C): it builds the graph
(``qra.experiments.replication.make_graph``), places the attackers and their targets, draws the attack epoch and
the Poisson traffic (all from :func:`qra.framework.spec.derive_seed` streams, so paired scenarios that differ only
in the attack condition share graph, attackers, epoch and traffic), runs ``sequence_net.run_sequence`` with
``record_events=True``, the spec's ``signalling``, ``issue_times_ps``, ``attack_start_ps`` / ``attack_end_ps`` and
the QBHA policies of :func:`qra.framework.attacks.policy_kwargs` (never ``reseed_modulo``), then exports every
observation level of the spec and writes one dataset scenario with :func:`qra.framework.builder.write_dataset`.

Traffic sources follow :func:`qra.framework.traffic.pairs`: attackers issue requests like any other node (a node
that never appears as ``src_uid`` would be an exact attacker locator in G1).

Layout (the builder's hive layout; observation levels are a table-name suffix instead of a directory)::

    <out_root>/view=<V>/table=<table>/scenario=<scenario_id>/part-0.parquet
    <out_root>/_index/scenario=<scenario_id>.json (+ .manifest.json: content key, spec, wall time, event counts)
    <out_root>/_censored/scenario=<scenario_id>.json   only for a run stopped by the wall-time budget

Tables of one scenario (``<obs>`` = ``obs_id`` of :func:`qra.framework.spec.observation_variants`, e.g.
``d0_l0.01_b0.05``; ``<w>`` = window width, e.g. ``100ms``):

* G0: ``g0_scenario`` (one row: factors, horizon, drawn attack epoch, simulator event counts, split),
  ``g0_events`` (the event log of docs/ids/07 with fixed dtypes), ``g0_requests`` (``ctrl.results()``),
  ``g0_truth`` (:func:`qra.framework.attacks.truth_table`), ``g0_node_map``, ``g0_loss_log__<obs>``;
* G1 ``g1_controller__<obs>``, G3 ``g3_measurement__<obs>``; G2 ``g2_node`` once (the exporter's node-local view
  has no observation factor: :func:`run_scenario` checks that every level gives the same table);
* labels ``labels_requests`` and ``labels_window_<w>`` (labels never depend on the observation level);
* features ``features_window_<w>__<obs>`` (:func:`qra.framework.features.window_features` on that level's G1).

Labels and features carry ``split`` and ``sampling_weight``. The split is drawn per split group
(:func:`qra.framework.spec.split_group`: scenarios with one seed share traffic, attackers and epoch, so they must
share a split): :func:`assign_split` cycles ``train, test, train, val, train`` over the campaign's seeds in
order, so every block of five seeds gives 3/1/1 seeds and, since each seed holds every cell of the campaign's
factorial, the splits are stratified by topology, hardware, condition and attack presence. ``sampling_weight`` is
pi_operational / pi_campaign of the scenario's stratum (docs/ids/04 §5); no operational prevalence is declared
yet, so it is 1.0.

Budgets: the simulation stops at its next event once ``wall_budget_s`` has elapsed since the scenario started,
or (``max_sim_events``, off by default) before it would execute more than that many SeQUeNCe events; the
scenario is then *censored* (``censored=True`` with a reason and ``censor_kind`` ``wall`` | ``events`` in the
returned dict and in ``_censored/``), and nothing is written to the dataset (a partial run would not be
reproducible by key); an earlier generation of that scenario, if any, is left in place with its (now stale)
sidecar key. Which scenarios a wall-time budget censors depends on the host and its load; an event budget
censors the same scenarios on every machine, so a campaign whose composition must be reproducible sets
``max_sim_events`` and keeps the wall-time budget as a last-resort safety valve.

Reuse: the index sidecar carries the content key of :func:`scenario_key_spec` (spec, runner settings, split, code
and library versions; :mod:`qra.metrics.provenance`), so a finished scenario is skipped while its key is valid
and every data file listed in its index still has its recorded SHA-256 (a deleted or damaged table is
regenerated), and a censored one while its recorded budget of the same kind is at least the current one.

Paired scenarios (same seed, other attack condition) share the simulation seed and the traffic on purpose
(paired comparisons), so their observable traces coincide until the attack first acts: never publish two of
them together (:func:`qra.framework.builder.write_release` refuses such twins by default).
"""
from __future__ import annotations

import contextlib
import copy
import json
import os
import threading
import time
from dataclasses import fields
from pathlib import Path

import numpy as np
import pandas as pd

from ..experiments.sequence_net import EVENT_KEYS, RunSpec, run_sequence
from ..metrics.provenance import cache_status, reuse_allowed, run_key, sidecar_path
from ..physical.params import HardwareProfile
from . import attacks, builder, exporter, features, labels, spec, topologies, traffic, validator

RUNNER_VERSION = 1
# reference windows (width_ps, stride_ps), docs/ids/02 §4: stride = W / 2. W = 10 ms is left out by default: the
# MVP's 10 ms collection delay is a full window, which event-time windows cannot hold (features.window_features)
REFERENCE_WINDOWS_PS = ((10**11, 5 * 10**10), (10**12, 5 * 10**11))
TIME_BASIS = "event"
WALL_BUDGET_S = 3600.0
SPLIT_CYCLE = ("train", "test", "train", "val", "train")
SAMPLING_WEIGHT = 1.0
ISSUE_T0_PS = 10**6        # first Poisson arrival after the start of the run (as the legacy first slot)
CENSORED_DIR = "_censored"
G2_TABLE = "g2_node"

# fixed dtypes (the builder refuses a table whose schema differs between scenarios; an all-missing object column
# would otherwise be written as string in one scenario and as bool in another)
EVENT_DTYPES = {"t_ps": "int64", "request_id": "Int64", "approved": "boolean", "n_attempts": "Int64",
                "label_fidelity": "float64", "reported_success": "boolean", "latency_ps": "Int64",
                "g0_natural_success": "boolean", "g0_decided": "boolean", "g0_executed": "boolean",
                "g0_f_phi_plus": "float64", "g0_concurrence": "float64"}
REQUEST_COLUMNS = {
    "request_id": "int64", "src": "Int64", "dst": "Int64", "route": "str", "hops": "Int64", "approved": "boolean",
    "outcome": "str", "t_issue": "Int64", "t_start": "Int64", "t_end": "Int64", "t_done": "Int64",
    "latency_ps": "Int64", "path": "str", "eg_success": "Int64", "eg_fail": "Int64", "swaps": "Int64",
    "swaps_ok": "Int64", "n_fail_natural": "Int64", "n_fail_malicious": "Int64", "triggered": "Int64",
    "eligible_swaps": "Int64", "esb_accept": "Int64", "esb_reject": "Int64", "delivered": "Int64",
    "pairs_wasted": "Int64", "t_outcome_known_ps": "Int64", "latency_known_ps": "Int64",
    "del_F_phi_plus": "float64", "del_F_phi_minus": "float64", "del_F_psi_plus": "float64",
    "del_F_psi_minus": "float64", "del_best_bell": "str", "del_F_best": "float64", "del_concurrence": "float64",
    "del_negativity": "float64", "del_label_fidelity": "float64", "above_threshold": "Int64",
}


# ---------------------------------------------------------------------------------------------
# Scenario set-up
# ---------------------------------------------------------------------------------------------
def assign_split(resolved: dict, seeds=None) -> str:
    """Split of a scenario, constant over its split group: the campaign's ``split_cycle`` (default
    :data:`SPLIT_CYCLE`) indexed by the rank of its seed among the campaign's ``seeds`` (the seed itself when
    ``seeds`` is not given, i.e. ``seeds: k``)."""
    seed = int(resolved["seed"])
    rank = sorted(int(s) for s in seeds).index(seed) if seeds is not None else seed
    cycle = tuple(resolved.get("split_cycle") or SPLIT_CYCLE)
    return cycle[rank % len(cycle)]


def hardware_profile(hardware: dict) -> HardwareProfile:
    """``HardwareProfile`` of a resolved hardware block (its ``params``, else profile file + overrides), with
    every value coerced to its field type (a spec read back from JSON may hold ``2`` for ``2.0``)."""
    kw = dict(hardware.get("params") or spec.hardware_params(hardware))
    for f in fields(HardwareProfile):
        v = kw.get(f.name)
        if v is None:
            continue
        if f.name == "decoherence_errors":
            kw[f.name] = tuple(float(x) for x in v)
        elif f.type in ("int", "int | None"):
            kw[f.name] = int(v)
        elif f.type in ("float", "float | None"):
            kw[f.name] = float(v)
    return HardwareProfile(**kw)


def node_uid_map(graph, rng: np.random.Generator) -> dict:
    """Graph node -> exported uid (``u07``) through a permutation drawn from ``rng`` (the exporter's format)."""
    nodes = sorted(graph.nodes)
    width = max(2, len(str(len(nodes) - 1)))
    return {v: f"u{int(p):0{width}d}" for v, p in zip(nodes, rng.permutation(len(nodes)))}


def _sequential_issue_times(graph, pairs: list, hw: HardwareProfile, slot_ps: int, window_ps: int) -> list[int]:
    """Issue instants that ``run_sequence`` gives the legacy slots (``issue_times_ps=None``), for the epoch draw."""
    from sequence.constants import SPEED_OF_LIGHT

    from ..routing.hops import HopRouting
    routing = HopRouting(graph)
    hop_ps = int(hw.link_length_km * 1e3 / SPEED_OF_LIGHT)
    t, out = 10**6, []
    for s, d in pairs:
        route = routing.route(s, d)
        setup = 3 * (len(route) - 1 if route else 0) * hop_ps + 10**6
        out.append(t)
        t += max(slot_ps, setup + window_ps + 10**6)
    return out


def _seed_of(*entropy: int) -> int:
    return int(np.random.SeedSequence([int(e) for e in entropy]).generate_state(1)[0])


def matched_benign_prob(pairs: list, routes: list, issue_times, t_on_ps: int, t_off_ps: int, node, target,
                        intensity: float) -> float:
    """Incidence-matched benign fault probability (docs/benchmark/00_protocol.md §3): the attack of the same
    scenario acts on ``intensity`` x (planned first-attempt swaps at ``node`` of requests from ``target`` issued in
    the episode); a benign fault of probability p at ``node`` acts on p x (all planned first-attempt swaps at
    ``node`` in the episode). Equal expected incidence gives p = intensity x eligible / total. Computed from the
    scenario design (pairs, routes, schedule) before the simulation, never from detection results."""
    total = eligible = 0
    for i, ((s, _d), route) in enumerate(zip(pairs, routes)):
        t = issue_times[i] if issue_times is not None else None
        if t is not None and not t_on_ps <= t < t_off_ps:
            continue
        if node in topologies.interior_nodes(route):
            total += 1
            eligible += int(s == target)
    return float(intensity) * eligible / total if total else 0.0


def build_run(resolved: dict) -> dict:
    """Everything drawn before the simulation: graph, attackers, targets, epoch, traffic and the ``RunSpec``."""
    topo, att, tr = resolved["topology"], resolved["attack"], resolved["traffic"]
    hw = hardware_profile(resolved["hardware"])
    graph = topologies.make_bench_graph(topo["family"], topo["n"], topo["param"], spec.derive_seed(resolved, "topology"))
    rng_att = np.random.default_rng(spec.derive_seed(resolved, "attack"))
    attackers = attacks.place_attackers(graph, att["n_attackers"], att["placement"], rng_att,
                                        fixed=att.get("attacker_node"))
    targets = attacks.choose_targets(graph, attackers, att["target_mode"], rng_att, fixed=att.get("target_node"),
                                     choice=att.get("target_choice", "uniform"))
    rng_tr = np.random.default_rng(spec.derive_seed(resolved, "traffic"))
    issue_times = traffic.issue_times(tr, rng_tr, t0_ps=ISSUE_T0_PS)
    first_target = targets[attackers[0]] if attackers else None
    dest_sets = ({topologies.R1R2_SOURCE: topologies.R1R2_DESTINATIONS} if topo["family"] == "r1r2" else None)
    if tr.get("target_dest", "uniform") == "via_attacker":
        if dest_sets is not None or first_target is None:
            raise ValueError("target_dest via_attacker needs an attacker with a target (and no fixed destination sets)")
        dests = topologies.destinations_via(graph, first_target, attackers[0])
        if not dests:
            raise ValueError(f"no route from target {first_target} crosses attacker {attackers[0]}")
        dest_sets = {first_target: dests}
    pairs = traffic.pairs(tr, graph, rng_tr, target=first_target, dest_sets=dest_sets)
    routing = resolved.get("routing")
    explicit = None
    if routing is not None and routing["policy"] == "diverse":
        explicit = topologies.diverse_routes(graph, pairs, float(routing["diverse_frac"]), int(routing["max_stretch"]),
                                             np.random.default_rng(spec.derive_seed(resolved, "routing")))
    slot_ps = int(round(1e12 / tr["rate_per_s"]))
    times = issue_times if issue_times is not None else _sequential_issue_times(graph, pairs, hw, slot_ps,
                                                                                 tr["window_ps"])
    horizon_ps = int(times[-1]) if times else 0
    sch = att["schedule"]
    t_on, t_off = attacks.random_schedule(horizon_ps, sch["onset_frac"], sch["duration_frac"],
                                          np.random.default_rng(spec.derive_seed(resolved, "schedule")),
                                          model=sch.get("model", "onset_range"))
    from ..routing.hops import HopRouting
    hop = HopRouting(graph)
    planned = [(explicit[i] if explicit is not None and explicit[i] is not None else hop.route(s, d))
               for i, (s, d) in enumerate(pairs)]
    benign_faults, benign_prob = [], None
    if att["condition"] in attacks.BENIGN_CONDITIONS:
        bp = att["benign_prob"]
        benign_prob = (matched_benign_prob(pairs, planned, times, int(t_on), int(t_off), attackers[0], first_target,
                                           float(att["intensity"])) if bp == "matched" else float(bp))
        benign_faults = [dict(node=attackers[0], kind=attacks.BENIGN_CONDITIONS[att["condition"]], prob=benign_prob,
                              t_on_ps=int(t_on), t_off_ps=int(t_off), seed=spec.derive_seed(resolved, "benign"))]
    policy_seed = spec.derive_seed(resolved, "policy")
    policies = {}
    for a in attackers:
        kw = attacks.policy_kwargs(att["condition"], att["intensity"], f"n{targets[a]}", att["target_mode"],
                                   seed=_seed_of(policy_seed, a), control_delay_ps=att.get("control_delay_ps", 0))
        if kw is not None:
            policies[a] = kw
    run = RunSpec(graph, hw, pairs, seed=spec.derive_seed(resolved, "simulation"), policies=policies,
                  slot_ps=slot_ps, window_ps=int(tr["window_ps"]), signalling=resolved["signalling"],
                  issue_times_ps=issue_times, attack_start_ps=int(t_on), attack_end_ps=int(t_off),
                  record_events=True, routes=explicit, benign_faults=benign_faults)
    uid = node_uid_map(graph, np.random.default_rng(spec.derive_seed(resolved, "node_uid")))
    return dict(graph=graph, hw=hw, attackers=attackers, targets=targets, pairs=pairs, horizon_ps=horizon_ps,
                t_on_ps=int(t_on), t_off_ps=int(t_off), run_spec=run, node_uid=uid, routes=planned,
                benign_prob=benign_prob, issue_times=times)


EPISODE_COLUMNS = {
    "scenario_id": "str", "kind": "str", "condition": "str", "mechanism": "str", "node": "Int64",
    "node_uid": "str", "target": "Int64", "target_uid": "str", "intensity": "float64", "benign_prob": "float64",
    "target_share": "float64", "target_dest": "str", "routing_policy": "str", "t_on_ps": "Int64",
    "t_off_ps": "Int64",
    "t_first_opportunity_ps": "Int64", "t_first_action_ps": "Int64", "n_opportunities": "Int64",
    "n_actions": "Int64", "n_requests_affected": "Int64", "n_requests_exposed_planned": "Int64",
    "n_requests_in_episode": "Int64",
}


def episode_table(resolved: dict, sid: str, setup: dict, ctrl) -> pd.DataFrame:
    """G0 episode truth of the benchmark (one row): kind ``none`` | ``attack`` | ``benign``, its position and
    target, the episode ``[t_on, t_off)``, the first opportunity (first swap at the position that the attack or
    fault could act on) and the first action actually applied, and their counts. ``n_requests_exposed_planned``:
    requests issued in the episode whose planned route has the position as interior node (from the target, for
    an attack). Ground truth only: never exported to a view."""
    att, tr = resolved["attack"], resolved["traffic"]
    cond = att["condition"]
    kind = "none" if cond == "none" else ("benign" if cond in attacks.BENIGN_CONDITIONS else "attack")
    uid = setup["node_uid"]
    node = setup["attackers"][0] if setup["attackers"] and kind != "none" else None
    target = setup["targets"].get(node) if node is not None else None
    t_on, t_off = setup["t_on_ps"], setup["t_off_ps"]
    first_opp = first_act = None
    n_opp = n_act = 0
    affected = set()
    if kind == "attack":
        for rec in ctrl.swap_log:
            if rec["node"] != f"n{node}" or not rec.get("eligible"):
                continue
            n_opp += 1
            first_opp = rec["t_ps"] if first_opp is None else first_opp
            if rec.get("triggered"):
                n_act += 1
                first_act = rec["t_ps"] if first_act is None else first_act
                affected.add(rec["request_id"])
    elif kind == "benign":
        for rec in ctrl.benign_log:
            n_opp += 1
            first_opp = rec["t_ps"] if first_opp is None else first_opp
            if rec["hit"]:
                n_act += 1
                first_act = rec["t_ps"] if first_act is None else first_act
                affected.add(rec["request_id"])
    exposed = in_ep = 0
    if node is not None:
        for i, ((s, _d), route) in enumerate(zip(setup["pairs"], setup["routes"])):
            if not t_on <= setup["issue_times"][i] < t_off:
                continue
            in_ep += 1
            if node in topologies.interior_nodes(route) and (kind == "benign" or s == target):
                exposed += 1
    mech = (attacks.BENIGN_CONDITIONS.get(cond) if kind == "benign"
            else attacks.CONDITION_POLICY[cond][0] if kind == "attack" else None)
    row = dict(scenario_id=sid, kind=kind, condition=cond, mechanism=mech, node=node,
               node_uid=uid.get(node) if node is not None else None, target=target,
               target_uid=uid.get(target) if target is not None else None, intensity=float(att["intensity"]),
               benign_prob=setup.get("benign_prob"), target_share=tr.get("target_share"),
               target_dest=tr.get("target_dest", "uniform") if tr.get("pair_distribution") == "hot_target" else None,
               routing_policy=(resolved.get("routing") or {}).get("policy", "shortest"), t_on_ps=t_on, t_off_ps=t_off,
               t_first_opportunity_ps=first_opp, t_first_action_ps=first_act, n_opportunities=n_opp, n_actions=n_act,
               n_requests_affected=len(affected - {None}), n_requests_exposed_planned=exposed,
               n_requests_in_episode=in_ep)
    df = pd.DataFrame([row], columns=list(EPISODE_COLUMNS))
    for c, dt in EPISODE_COLUMNS.items():
        df[c] = _strings(df[c]) if dt == "str" else df[c].astype(dt)
    return df


# ---------------------------------------------------------------------------------------------
# Wall-time budget
# ---------------------------------------------------------------------------------------------
def _run_capped(tl, max_events: int, state: dict) -> None:
    """SeQUeNCe's ``Timeline.run`` loop that also stops, re-queueing the event, before executing event number
    ``max_events + 1`` of the timeline (``run_counter``); sets ``state["events_exceeded"]`` then. Same events
    in the same order as ``Timeline.run`` otherwise, so a run that stays within the budget is unchanged."""
    tl.is_running = True
    while len(tl.events) > 0:
        event = tl.events.pop()
        if event.time >= tl.stop_time:
            tl.schedule(event)
            break
        if event.is_invalid():
            continue
        if tl.run_counter >= max_events:
            tl.schedule(event)
            state["events_exceeded"] = True
            break
        tl.time = event.time
        event.process.run()
        tl.run_counter += 1
    tl.is_running = False


@contextlib.contextmanager
def _wall_clock_guard(deadline: float | None, max_events: int | None = None):
    """Stop every SeQUeNCe ``Timeline.run`` started in the block at its next event once ``time.perf_counter()``
    passes ``deadline`` (``Timeline.run`` re-queues an event at or after ``stop_time`` and returns), or before
    the timeline executes more than ``max_events`` events (:func:`_run_capped`). Yields a dict whose
    ``expired`` (wall time) or ``events_exceeded`` (event budget) is True when a run was cut. Adds no
    simulation event, so an uncut run is unchanged."""
    state = {"expired": False, "events_exceeded": False}
    if deadline is None and max_events is None:
        yield state
        return
    from sequence.kernel.timeline import Timeline
    original = Timeline.run

    def run(tl):
        if deadline is None:
            return _run_capped(tl, max_events, state)
        lock = threading.Lock()
        done = [False]

        def expire():
            with lock:
                if not done[0]:
                    state["expired"] = True
                    tl.stop_time = -1

        remaining = deadline - time.perf_counter()
        if remaining <= 0:
            expire()
        timer = threading.Timer(max(remaining, 0.0), expire)
        timer.daemon = True
        timer.start()
        try:
            return original(tl) if max_events is None else _run_capped(tl, max_events, state)
        finally:
            with lock:
                done[0] = True
            timer.cancel()

    Timeline.run = run
    try:
        yield state
    finally:
        Timeline.run = original


# ---------------------------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------------------------
def events_frame(event_log: list[dict]) -> pd.DataFrame:
    """The G0 event log as a DataFrame with exactly ``EVENT_KEYS`` and fixed dtypes (strings as objects)."""
    df = pd.DataFrame(event_log, columns=list(EVENT_KEYS))
    for col in EVENT_KEYS:
        df[col] = df[col].astype(EVENT_DTYPES[col]) if col in EVENT_DTYPES else _strings(df[col])
    return df


def requests_frame(results: list[dict]) -> pd.DataFrame:
    """``ctrl.results()`` with the fixed columns of :data:`REQUEST_COLUMNS` (``rid`` renamed ``request_id``)."""
    df = pd.DataFrame(results).rename(columns={"rid": "request_id"})
    out = pd.DataFrame(index=df.index)
    for col, dtype in REQUEST_COLUMNS.items():
        s = df[col] if col in df.columns else pd.Series([None] * len(df), index=df.index, dtype=object)
        out[col] = _strings(s) if dtype == "str" else s.astype(dtype)
    return out.reset_index(drop=True)


def _strings(s: pd.Series) -> pd.Series:
    """Object column of str / None (missing values of any kind become None)."""
    vals = s.astype(object).where(s.notna(), None)
    return pd.Series([None if v is None else str(v) for v in vals], index=s.index, dtype=object)


def _uids(keys, uid: dict):
    return [None if k is None or (isinstance(k, float) and np.isnan(k)) else uid[int(k)] for k in keys]


def request_label_table(events: pd.DataFrame, truth: pd.DataFrame, uid: dict) -> pd.DataFrame:
    """:func:`labels.request_labels` with node ids exported as uids (``src_uid``, ``dst_uid``, ``route_uids``):
    a released label table must not hand out the simulator's node indices."""
    df = labels.request_labels(events, truth)
    routes = ["-".join(uid[int(v)] for v in r.split("-")) if isinstance(r, str) and r else None
              for r in df["route"]]
    out = df.drop(columns=["src", "dst", "route"])
    pos = out.columns.get_loc("t_issue_ps") + 1
    out.insert(pos, "src_uid", pd.Series(_uids(df["src"], uid), dtype=object))
    out.insert(pos + 1, "dst_uid", pd.Series(_uids(df["dst"], uid), dtype=object))
    out.insert(pos + 2, "route_uids", pd.Series(routes, dtype=object))
    return out


def width_tag(width_ps: int) -> str:
    """``100ms``-style name of a window width."""
    for unit, ps in (("s", 10**12), ("ms", 10**9), ("us", 10**6), ("ns", 10**3)):
        if width_ps % ps == 0:
            return f"{width_ps // ps}{unit}"
    return f"{width_ps}ps"


def _with_split(df: pd.DataFrame, split: str, weight: float) -> pd.DataFrame:
    return df.assign(split=split, sampling_weight=float(weight))


def _scenario_row(resolved: dict, sid: str, setup: dict, ctrl, t_end_ps: int, split: str, weight: float
                  ) -> pd.DataFrame:
    topo, att, tr = resolved["topology"], resolved["attack"], resolved["traffic"]
    row = dict(scenario_id=sid, campaign=resolved.get("campaign"), topology_family=topo["family"],
               n_nodes=int(topo["n"]), topology_param=float(topo["param"]), hardware_profile=setup["hw"].name,
               signalling=resolved["signalling"], condition=att["condition"], n_attackers=int(att["n_attackers"]),
               placement=att["placement"], target_mode=att["target_mode"], intensity=float(att["intensity"]),
               traffic_model=tr["model"], n_requests=int(tr["n_requests"]), rate_per_s=float(tr["rate_per_s"]),
               window_ps=int(tr["window_ps"]), seed=int(resolved["seed"]), horizon_ps=int(setup["horizon_ps"]),
               schedule_t_on_ps=setup["t_on_ps"], schedule_t_off_ps=setup["t_off_ps"], t_end_ps=int(t_end_ps),
               sim_events_executed=int(ctrl.tl.run_counter), sim_events_scheduled=int(ctrl.tl.schedule_counter),
               split=split, sampling_weight=float(weight))
    return pd.DataFrame([row])


def scenario_tables(resolved: dict, sid: str, setup: dict, ctrl, split: str, weight: float = SAMPLING_WEIGHT,
                    windows=REFERENCE_WINDOWS_PS) -> dict[str, pd.DataFrame]:
    """Every table of one finished scenario (module docstring), keyed by builder table name."""
    att = resolved["attack"]
    uid = setup["node_uid"]
    events = events_frame(ctrl.event_log)
    truth = attacks.truth_table(setup["attackers"], setup["targets"], att["condition"], att["target_mode"],
                                att["intensity"], setup["t_on_ps"], setup["t_off_ps"], node_uid=uid,
                                scenario_id=sid, control_delay_ps=att.get("control_delay_ps", 0))
    t_end_ps = int(events["t_ps"].max()) + 1 if len(events) else 1
    tables = {"g0_scenario": _scenario_row(resolved, sid, setup, ctrl, t_end_ps, split, weight),
              "g0_events": events, "g0_requests": requests_frame(ctrl.results()), "g0_truth": truth,
              "labels_requests": _with_split(request_label_table(events, truth, uid), split, weight),
              "g0_episode": episode_table(resolved, sid, setup, ctrl)}
    grid = {}
    for width, stride in windows:
        tag = width_tag(int(width))
        grid[tag] = labels.make_windows(t_end_ps, int(width), int(stride))
        tables[f"labels_window_{tag}"] = _with_split(labels.window_labels(events, truth, grid[tag]), split, weight)
    scenario = {"graph": setup["graph"], "link_length_km": setup["hw"].link_length_km}
    g2 = None
    for obs in spec.observation_variants(resolved):
        obs_id = obs.pop("obs_id")
        rng = np.random.default_rng(spec.derive_seed(resolved, "observation"))   # same draws for every level
        views = exporter.export_views(events, scenario, obs, rng, node_uid=uid)
        if g2 is None:
            g2 = views[G2_TABLE]
            tables[G2_TABLE] = g2
            tables[exporter.NODE_MAP_TABLE] = views[exporter.NODE_MAP_TABLE]
        elif not g2.equals(views[G2_TABLE]):
            raise AssertionError(f"G2 differs between observation levels ({obs_id}): it is written once per scenario")
        for name in ("g1_controller", "g3_measurement", exporter.LOSS_TABLE):
            tables[f"{name}__{obs_id}"] = views[name]
        for tag, win in grid.items():
            feats = features.window_features(views["g1_controller"], win, time_basis=TIME_BASIS)
            tables[f"features_window_{tag}__{obs_id}"] = _with_split(feats, split, weight)
    leaked = [(n, c) for n, df in tables.items() if builder.view_of(n) != "G0" for c in df.columns
              if str(c).lower().startswith("g0_")]
    if leaked:
        raise AssertionError(f"ground-truth columns outside G0: {leaked}")
    return tables


# ---------------------------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------------------------
def scenario_key_spec(resolved: dict, split: str, windows=REFERENCE_WINDOWS_PS,
                      weight: float = SAMPLING_WEIGHT) -> dict:
    """What determines the files of a scenario (the content-key input written to the index sidecar): the
    resolved spec with its hardware parameters, plus the runner settings and the split."""
    key = copy.deepcopy(resolved)
    if "params" not in key["hardware"]:
        key["hardware"]["params"] = spec.hardware_params(key["hardware"])
    key["runner"] = {"version": RUNNER_VERSION, "windows_ps": [[int(w), int(s)] for w, s in windows],
                     "time_basis": TIME_BASIS, "issue_t0_ps": ISSUE_T0_PS, "split": split,
                     "sampling_weight": float(weight)}
    return key


def censored_path(out_root: Path | str, scenario_id: str) -> Path:
    return Path(out_root) / CENSORED_DIR / f"scenario={scenario_id}.json"


def _write_json(obj: dict, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _summary(sid: str, resolved: dict, split: str) -> dict:
    return dict(scenario_id=sid, family=resolved["topology"]["family"], n=int(resolved["topology"]["n"]),
                profile=Path(resolved["hardware"]["profile"]).stem, condition=resolved["attack"]["condition"],
                seed=int(resolved["seed"]), n_requests=int(resolved["traffic"]["n_requests"]), split=split)


def _reusable_censoring(rec: dict, key: str, wall_budget_s: float | None, max_sim_events: int | None) -> bool:
    """A censoring record still holds when its key is current and the budget that cut the run (its
    ``censor_kind``; records without one are wall-time ones) is at least the current budget of that kind."""
    if rec.get("key") != key:
        return False
    if rec.get("censor_kind", "wall") == "events":
        budget = rec.get("max_sim_events")
        return budget is not None and max_sim_events is not None and budget >= max_sim_events
    budget = rec.get("wall_budget_s")
    return budget is not None and wall_budget_s is not None and budget >= wall_budget_s


def _cached(summary: dict, stored: dict, t0: float, n_req: int, index) -> dict:
    """Summary of a reused scenario: the stored run statistics, with ``wall_s`` of this call (the stored one
    is kept as ``generated_wall_s``)."""
    wall = time.perf_counter() - t0
    return {**summary, **stored, "generated_wall_s": stored.get("wall_s"), "wall_s": wall,
            "wall_s_per_request": wall / max(n_req, 1), "status": "cached", "index": index}


def run_scenario(resolved_spec: dict, out_root: Path | str, *, split: str | None = None,
                 sampling_weight: float = SAMPLING_WEIGHT, windows=REFERENCE_WINDOWS_PS,
                 wall_budget_s: float | None = WALL_BUDGET_S, reuse: bool = True,
                 max_sim_events: int | None = None) -> dict:
    """Simulate one resolved scenario (``spec.expand_campaign``) and write its dataset under ``out_root``.

    ``split`` defaults to :func:`assign_split` (seed rank = seed). ``windows``: (width_ps, stride_ps) of the
    window labels and features. ``wall_budget_s`` (None = unlimited) and ``max_sim_events`` (None = unlimited,
    the default): wall-time and simulator-event budgets of the scenario, see the module docstring. With
    ``reuse``, a scenario whose index sidecar holds the current content key and whose data files are intact (or
    a censoring record with at least this budget) is not run again.

    Returns a summary dict: ``scenario_id``, ``status`` (``ok`` | ``cached`` | ``censored``), ``censored``,
    ``censor_kind``, ``reason``, ``split``, ``wall_s`` (whole call; a cached scenario also has the stored
    ``generated_wall_s``), ``sim_wall_s``, ``post_wall_s``, ``wall_s_per_request``, ``sim_events_executed`` /
    ``sim_events_scheduled`` (SeQUeNCe timeline counters), ``n_event_rows``, ``n_attack_decided`` /
    ``n_attack_executed`` (G0 ``SWAP`` rows where an attacker decided / applied a malicious action),
    ``outcomes`` (count per request outcome), ``n_tables`` and ``index`` (path), plus the scenario factors.
    """
    t0 = time.perf_counter()
    out_root = Path(out_root)
    resolved = copy.deepcopy(resolved_spec)
    sid = spec.scenario_id(resolved)
    split = split or assign_split(resolved)
    key_spec = scenario_key_spec(resolved, split, windows, sampling_weight)
    summary = _summary(sid, resolved, split)
    idx = builder.index_path(out_root, sid)
    cens = censored_path(out_root, sid)
    n_req = int(resolved["traffic"]["n_requests"])
    if reuse:
        # the sidecar key covers the index file only: every data file it lists must also be intact
        if reuse_allowed(cache_status(idx, key_spec)) and validator.check_file_integrity(out_root, sid).passed:
            side = json.loads(sidecar_path(idx).read_text(encoding="utf-8"))
            return _cached(summary, side.get("run", {}), t0, n_req, str(idx))
        if cens.exists():
            rec = json.loads(cens.read_text(encoding="utf-8"))
            if _reusable_censoring(rec, run_key(key_spec), wall_budget_s, max_sim_events):
                return _cached(summary, rec.get("run", {}), t0, n_req, None)

    setup = build_run(resolved)
    deadline = None if wall_budget_s is None else t0 + float(wall_budget_s)
    t_sim = time.perf_counter()
    with _wall_clock_guard(deadline, max_sim_events) as guard:
        ctrl, _ = run_sequence(setup["run_spec"])
    sim_wall_s = time.perf_counter() - t_sim
    n_req = len(setup["pairs"])
    swaps = [e for e in ctrl.event_log if e.get("kind") == "SWAP"]
    stats = dict(sim_wall_s=sim_wall_s, sim_events_executed=int(ctrl.tl.run_counter),
                 sim_events_scheduled=int(ctrl.tl.schedule_counter), n_event_rows=len(ctrl.event_log),
                 n_attack_decided=sum(bool(e.get("g0_decided")) for e in swaps),
                 n_attack_executed=sum(bool(e.get("g0_executed")) for e in swaps),
                 wall_budget_s=wall_budget_s, max_sim_events=max_sim_events)
    if guard["expired"] or guard["events_exceeded"]:
        wall = time.perf_counter() - t0
        kind = "events" if guard["events_exceeded"] else "wall"
        what = (f"event budget of {max_sim_events} simulator events" if kind == "events"
                else f"wall-time budget of {wall_budget_s} s")
        run = dict(stats, censored=True, censor_kind=kind, wall_s=wall, wall_s_per_request=wall / max(n_req, 1),
                   reason=f"{what} exceeded at simulation time {int(ctrl.tl.now())} ps "
                          f"(horizon {setup['horizon_ps']} ps)")
        _write_json({"scenario_id": sid, "key": run_key(key_spec), "censor_kind": kind,
                     "wall_budget_s": wall_budget_s, "max_sim_events": max_sim_events, "run": run,
                     "spec": key_spec}, cens)
        return {**summary, **run, "status": "censored", "index": None}

    t_post = time.perf_counter()
    tables = scenario_tables(resolved, sid, setup, ctrl, split, sampling_weight, windows)
    outcomes = {str(k): int(v) for k, v in tables["g0_requests"]["outcome"].value_counts().sort_index().items()}
    run = dict(stats, censored=False, censor_kind=None, reason=None, outcomes=outcomes, n_tables=len(tables),
               post_wall_s=time.perf_counter() - t_post)
    # the sidecar is written with the data, so its wall time stops just before the write
    run.update(wall_s=time.perf_counter() - t0)
    run["wall_s_per_request"] = run["wall_s"] / max(n_req, 1)
    builder.write_dataset(out_root, sid, tables, key_spec, extra={"run": run})
    if cens.exists():
        cens.unlink()
    wall = time.perf_counter() - t0
    return {**summary, **run, "wall_s": wall, "wall_s_per_request": wall / max(n_req, 1), "status": "ok",
            "index": str(idx)}
