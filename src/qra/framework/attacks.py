"""Attack set-up for IDS campaigns: placement, targets, schedule, QBHA policy kwargs and the G0 truth table.

Attack randomness comes from generators the caller derives from the scenario seed (``spec.derive_seed``),
separate from the physical streams (audit E2). Placement and targets are drawn in every condition, also
``none``, so that paired scenarios (same seed, different condition) see the same nodes and traffic.
"""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd

# fixed: explicit node (benchmark ambiguity case); relay: uniform among nodes interior to >= 1 hop-count route
PLACEMENTS = ("random", "degree", "betweenness", "fixed", "relay")
TARGET_CHOICES = ("uniform", "relayed")   # relayed: a source with >= 1 route through the attacker
# "all": untargeted (every swap at the attacker is eligible, ``QBHAPolicy(targeted=False)``)
TARGET_MODES = ("source", "destination", "either", "all")
TARGET_ROLE = {"source": "initiator", "destination": "responder", "either": "either", "all": "all"}
# condition -> QBHAPolicy fields (variant, report_success, control_mode); "none" installs no policy
CONDITION_POLICY = {
    "abort": ("abort", False, "drop"),
    "operation_success": ("operation", True, "drop"),
    "operation_fail": ("operation", False, "drop"),
    "control_drop": ("control", False, "drop"),
    "control_flip": ("control", False, "flip"),
    "control_delay": ("control", False, "delay"),
}
# benign controls of the IDS benchmark: a fault episode at the attacker's position and schedule, no attacker
BENIGN_CONDITIONS = {"benign_avail": "swap_fail", "benign_integ": "gate_depol"}
CONDITIONS = ("none",) + tuple(CONDITION_POLICY) + tuple(BENIGN_CONDITIONS)
TRUTH_COLUMNS = ("scenario_id", "node", "node_name", "node_uid", "is_attacker", "condition", "variant",
                 "report_success", "control_mode", "control_delay_ps", "target", "targets", "target_name",
                 "target_uid", "target_mode", "target_role", "targeted", "intensity", "t_on_ps", "t_off_ps")
# fixed dtypes, so that the (empty) table of a ``none`` scenario has the same Parquet schema as an attacked one
TRUTH_DTYPES = {"node": "Int64", "is_attacker": "boolean", "report_success": "boolean",
                "control_delay_ps": "Int64", "target": "Int64", "targeted": "boolean", "intensity": "float64",
                "t_on_ps": "Int64", "t_off_ps": "Int64"}
SCHEDULE_MODELS = ("onset_range", "stationary")


def _node_list(graph) -> list:
    try:
        return sorted(graph.nodes)
    except TypeError:
        return list(graph.nodes)


def place_attackers(graph, k: int, placement: str, rng: np.random.Generator, fixed=None) -> list:
    """``k`` attacker nodes: uniformly at random, or the ``k`` highest-degree / highest-betweenness nodes.

    Ranking ties are broken by one uniform draw per node (in sorted node order), so the result is
    deterministic for a given generator state. Returned in selection (rank) order, as plain ints.
    """
    nodes = _node_list(graph)
    if not 0 <= k <= len(nodes):
        raise ValueError(f"k={k} attackers for a graph of {len(nodes)} nodes")
    if placement not in PLACEMENTS:
        raise ValueError(f"unknown placement {placement!r}; expected one of {PLACEMENTS}")
    if k == 0:
        return []
    if placement == "fixed":
        if fixed is None or k != 1:
            raise ValueError("placement fixed needs one explicit attacker node")
        return [_plain(fixed)]
    if placement == "relay":
        relay = sorted(relayed_sources(graph))
        if len(relay) < k:
            raise ValueError(f"only {len(relay)} relaying nodes for k={k} attackers")
        idx = rng.choice(len(relay), size=k, replace=False)
        return [_plain(relay[int(i)]) for i in idx]
    if placement == "random":
        idx = rng.choice(len(nodes), size=k, replace=False)
        return [_plain(nodes[int(i)]) for i in idx]
    score = dict(graph.degree()) if placement == "degree" else nx.betweenness_centrality(graph)
    jitter = dict(zip(nodes, rng.random(len(nodes))))
    return [_plain(v) for v in sorted(nodes, key=lambda v: (-score[v], jitter[v]))[:k]]


def relayed_sources(graph) -> dict:
    """{node: sorted sources s such that the node is interior to the hop-count route from s to some destination}
    for every node that relays at least one route (``qra.routing.hops.HopRouting``)."""
    from ..routing.hops import HopRouting
    routing = HopRouting(graph)
    out: dict = {}
    nodes = _node_list(graph)
    for s in nodes:
        for d in nodes:
            if s == d:
                continue
            r = routing.route(s, d)
            for v in (r[1:-1] if r else []):
                out.setdefault(v, set()).add(s)
    return {v: sorted(ss) for v, ss in out.items()}


def choose_targets(graph, attackers, mode: str, rng: np.random.Generator, fixed=None,
                   choice: str = "uniform") -> dict:
    """One target per attacker, uniform over the non-attacker nodes (original model).

    ``mode`` (source | destination | either | all) does not change the draw: it sets which end of a request
    the target is matched against (``policy_kwargs`` -> ``QBHAPolicy.target_role``); with ``all`` the
    attack is untargeted and the target is drawn only to keep the random stream of every mode the same.
    """
    if mode not in TARGET_MODES:
        raise ValueError(f"unknown target mode {mode!r}; expected one of {TARGET_MODES}")
    att = set(attackers)
    honest = [v for v in _node_list(graph) if v not in att]
    if attackers and not honest:
        raise ValueError("no non-attacker node to target")
    if fixed is not None:
        return {_plain(a): _plain(fixed) for a in attackers}
    if choice == "relayed":
        rel = relayed_sources(graph)
        out = {}
        for a in attackers:
            cand = [s for s in rel.get(a, []) if s not in att]
            if not cand:
                raise ValueError(f"attacker {a} relays no route of a non-attacker source")
            out[_plain(a)] = _plain(cand[int(rng.integers(len(cand)))])
        return out
    if choice != "uniform":
        raise ValueError(f"unknown target choice {choice!r}; expected one of {TARGET_CHOICES}")
    return {_plain(a): _plain(honest[int(rng.integers(len(honest)))]) for a in attackers}


def random_schedule(duration_ps: int, onset_frac, duration_frac, rng: np.random.Generator,
                    t0_ps: int = 0, model: str = "onset_range") -> tuple[int, int]:
    """One attack episode ``[t_on, t_off)`` with fractions of ``duration_ps``; ``t0 <= t_on <= t_off <= t0 +
    duration``.

    ``onset_range`` (default): onset ~ U(onset_frac), then length ~ U(duration_frac), ``t_off`` clipped at the
    end. The activity prior is then a function of time (zero before ``onset_frac[0]``, hump-shaped after), so a
    detector can learn it from the window time alone.
    ``stationary``: length ~ U(duration_frac), then onset ~ U(onset_frac[0] - length, onset_frac[1]) and the
    episode clipped to ``onset_frac``: P(attack active at t) is the same for every t in ``onset_frac`` (an
    episode that starts before ``onset_frac[0]`` or ends after ``onset_frac[1]`` is shortened).
    """
    if duration_ps < 0:
        raise ValueError(f"duration_ps must be >= 0, got {duration_ps}")
    if model not in SCHEDULE_MODELS:
        raise ValueError(f"unknown schedule model {model!r}; expected one of {SCHEDULE_MODELS}")
    (o_lo, o_hi), (d_lo, d_hi) = onset_frac, duration_frac
    if not (0 <= o_lo <= o_hi <= 1 and 0 <= d_lo <= d_hi <= 1):
        raise ValueError(f"fractions must satisfy 0 <= lo <= hi <= 1: {onset_frac}, {duration_frac}")
    if model == "stationary":
        length = rng.uniform(d_lo, d_hi)
        onset = rng.uniform(o_lo - length, o_hi)
        on, off = max(onset, o_lo), min(onset + length, o_hi)
        t_on = int(round(on * duration_ps))
        t_off = max(t_on, int(round(off * duration_ps)))
        return int(t0_ps) + t_on, int(t0_ps) + t_off
    onset = rng.uniform(o_lo, o_hi)
    length = rng.uniform(d_lo, d_hi)
    t_on = min(int(round(onset * duration_ps)), int(duration_ps))
    t_off = min(t_on + int(round(length * duration_ps)), int(duration_ps))
    return int(t0_ps) + t_on, int(t0_ps) + t_off


def policy_kwargs(condition: str, intensity: float, target_label: str, target_mode: str, seed: int = 0,
                  control_delay_ps: int = 0) -> dict | None:
    """Keyword arguments for ``qra.attacks.qbha.QBHAPolicy`` (without ``node``), or ``None`` for ``none``.

    ``target_label`` is the SeQUeNCe node name of the target (``"n<v>"``); ``target_mode`` maps to
    ``target_role`` (source -> initiator, destination -> responder, either -> either); ``all`` gives an
    untargeted policy (``targeted=False``: every swap of the attacker is eligible).
    """
    if condition == "none" or condition in BENIGN_CONDITIONS:
        return None
    if condition not in CONDITION_POLICY:
        raise ValueError(f"unknown condition {condition!r}; expected one of {CONDITIONS}")
    if target_mode not in TARGET_ROLE:
        raise ValueError(f"unknown target mode {target_mode!r}; expected one of {TARGET_MODES}")
    if not isinstance(target_label, str):
        raise TypeError(f"target_label must be a node name such as 'n3', got {target_label!r}")
    variant, report_success, control_mode = CONDITION_POLICY[condition]
    if condition == "control_delay" and control_delay_ps <= 0:
        raise ValueError("control_delay needs control_delay_ps > 0")
    return dict(variant=variant, targets=frozenset({target_label}), targeted=target_mode != "all",
                target_role=TARGET_ROLE[target_mode], intensity=float(intensity), report_success=report_success,
                control_mode=control_mode, control_delay_ps=int(control_delay_ps) if condition == "control_delay"
                else 0, seed=int(seed))


def truth_table(attackers, targets: dict, condition: str, target_mode: str, intensity: float, t_on_ps: int,
                t_off_ps: int, node_uid: dict | pd.DataFrame | None = None, scenario_id: str | None = None,
                control_delay_ps: int = 0) -> pd.DataFrame:
    """G0 attack truth: one row per attacker (none for condition ``none``), columns :data:`TRUTH_COLUMNS`
    with the dtypes :data:`TRUTH_DTYPES` (also when empty).

    ``node`` / ``target`` are graph indices, ``node_name`` / ``target_name`` SeQUeNCe names (``"n<v>"``),
    ``node_uid`` / ``target_uid`` the exported per-scenario ids (missing without a ``node_uid`` map, which is
    a ``{graph node: uid}`` dict or the exporter's ``node_map`` table with ``graph_node`` / ``node_uid``);
    ``targets`` is the comma-separated target set, ``target_role`` the ``QBHAPolicy`` role and
    ``[t_on_ps, t_off_ps)`` the attack epoch. This table is ground truth: it is never exported to a view.
    """
    rows = []
    if condition in CONDITION_POLICY:   # none and benign controls have no attacker
        if isinstance(node_uid, pd.DataFrame):
            node_uid = {_plain(g): u for g, u in zip(node_uid["graph_node"], node_uid["node_uid"])}
        uid = node_uid or {}
        for a in attackers:
            kw = policy_kwargs(condition, intensity, f"n{targets[a]}", target_mode, control_delay_ps=control_delay_ps)
            t = targets[a]
            rows.append(dict(scenario_id=scenario_id, node=_plain(a), node_name=f"n{a}", node_uid=uid.get(a),
                             is_attacker=True, condition=condition, variant=kw["variant"],
                             report_success=kw["report_success"],
                             control_mode=kw["control_mode"] if kw["variant"] == "control" else None,
                             control_delay_ps=kw["control_delay_ps"], target=_plain(t), targets=str(t),
                             target_name=f"n{t}", target_uid=uid.get(t), target_mode=target_mode,
                             target_role=kw["target_role"], targeted=kw["targeted"], intensity=float(intensity),
                             t_on_ps=int(t_on_ps), t_off_ps=int(t_off_ps)))
    df = pd.DataFrame(rows, columns=list(TRUTH_COLUMNS))
    return df.astype({c: TRUTH_DTYPES.get(c, "str") for c in TRUTH_COLUMNS})


def _plain(v):
    return int(v) if isinstance(v, (int, np.integer)) else v
