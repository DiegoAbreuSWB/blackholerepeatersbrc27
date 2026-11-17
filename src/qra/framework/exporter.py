"""Observable views (G1 controller, G2 node-local, G3 measurement) exported from the G0 event log.

Input is the G0 event log of ``docs/ids/07_implementation_contracts.md`` (one row per event, ``g0_*`` columns
hold ground truth). Output views never carry a ``g0_*`` column, never expose the simulator's node names
(``n<v>``) and stamp every observation with ``t_event_ps`` (when the fact happened) and ``t_available_ps``
(when the view's observer has it):

* ``g1_controller`` -- what a central controller receives: ``REQUEST_ISSUED``, ``RSVP_RESULT``,
  ``OUTCOME_KNOWN`` and the swap self-reports ``SWAP`` (``trust = possibly_compromised``). Each one arrives
  after the fibre propagation delay from its source node to the controller (hops * L / c, c = 2e8 m/s) plus
  ``collection_delay_ps``, and is lost independently with probability ``loss`` (lost rows go to the G0
  ``g0_loss_log`` only);
* ``g2_node`` -- per-node local records (``EG_HERALD`` at both endpoints, ``SWAP`` at the swapping node,
  ``SWAP_RESULT_RECEIVED`` at the receiver), available locally at ``t_event_ps``;
* ``g3_measurement`` -- a destructive measurement service. Only requests whose *observed* outcome
  (``OUTCOME_KNOWN`` with ``outcome = SUCCESS``) is a delivery are eligible, so the selection never depends
  on ground truth. Each eligible request's pair is measured with probability ``g3_budget``, at most once
  (audit finding L2; one request is one pair, however many ``DELIVERY`` rows it has), in one basis drawn
  from {XX, YY, ZZ}; the parity is drawn once from the true correlator of the delivered pair
  (P(+1) = (1 + <basis>) / 2), or uniformly when the log holds no ``DELIVERY`` for the request (no pair in
  the memories). The source orders the measurement once it knows the outcome, the far endpoint measures when
  the order reaches it (``t_measured_ps``), and the result reaches the controller after the propagation
  delay from both endpoints plus ``collection_delay_ps``; it is lost with probability ``loss`` like a G1
  report. Measured pairs are consumed: the G1 ``OUTCOME_KNOWN`` row of their request carries
  ``consumed_by_measurement = True``. ``pair_id`` numbers the measured pairs only.

Node names are replaced by ``node_uid`` strings (``u07``) through a permutation drawn per scenario (or passed
in as ``node_uid``); the mapping is returned in the G0 table ``g0_node_map`` and never inside a view.

Randomness: ``rng`` seeds four independent streams (node permutation, G3 draws, G1 loss, G3 loss) and every
eligible pair and G1 row always consumes the same draws, so the observation levels of one simulation exported
with the same ``rng`` seed share their random numbers (common random numbers: a larger ``g3_budget`` or
``loss`` measures or drops a superset of the pairs or rows, and the node permutation is unchanged).

``trust`` vocabulary: ``trusted`` (controller's own record), ``local`` (a node's record of its own action),
``possibly_compromised`` (a report authored by a repeater node, which an attacker may falsify),
``measured`` (G3 destructive measurement).
"""
from __future__ import annotations

import itertools
from collections.abc import Mapping
from typing import Any

import networkx as nx
import numpy as np
import pandas as pd

C_FIBER_M_PER_S = 2e8
PS = 10**12
BASES = ("XX", "YY", "ZZ")

VIEW_TABLES = ("g1_controller", "g2_node", "g3_measurement")
NODE_MAP_TABLE = "g0_node_map"
LOSS_TABLE = "g0_loss_log"
OBS_KEYS = ("collection_delay_ps", "loss", "g3_budget")

G1_KINDS = ("REQUEST_ISSUED", "RSVP_RESULT", "SWAP", "OUTCOME_KNOWN")
G1_COLUMNS = ["view", "kind", "request_id", "observer", "source", "trust", "t_event_ps", "t_available_ps",
              "node_uid", "peer_uid", "src_uid", "dst_uid", "route_uids", "approved", "reported_success",
              "outcome", "latency_ps", "consumed_by_measurement"]
G2_COLUMNS = ["view", "kind", "request_id", "observer", "source", "trust", "t_event_ps", "t_available_ps",
              "node_uid", "peer_uid", "n_attempts", "label_fidelity", "reported_success", "meas_bits"]
G3_COLUMNS = ["view", "kind", "request_id", "pair_id", "observer", "source", "trust", "measurer", "basis",
              "outcome_parity", "t_event_ps", "t_measured_ps", "t_available_ps", "cost_pairs"]
LOSS_COLUMNS = ["view", "lost_from", "missing_reason", *G1_COLUMNS[1:],
                *[c for c in G3_COLUMNS[1:] if c not in G1_COLUMNS]]
NODE_MAP_COLUMNS = ["view", "node", "graph_node", "node_uid"]

_DTYPES = {"request_id": "Int64", "t_event_ps": "int64", "t_available_ps": "Int64", "t_measured_ps": "int64",
           "latency_ps": "Int64", "n_attempts": "Int64", "pair_id": "int64", "cost_pairs": "int64",
           "outcome_parity": "int8", "approved": "boolean", "reported_success": "boolean",
           "consumed_by_measurement": "boolean", "label_fidelity": "float64"}
_NULLABLE = {"int64": "Int64", "int8": "Int8"}


def _get(row: dict, key: str) -> Any:
    """Event-log value, with NaN (pandas' encoding of an absent key) mapped to None."""
    v = row.get(key)
    return None if v is None or (isinstance(v, float) and v != v) else v


def _records(events: pd.DataFrame) -> list[dict]:
    """Rows as dicts with missing values as None (column-wise: iterating pandas' Arrow-backed strings row by
    row through ``to_dict('records')`` is ~20x slower)."""
    cols = {c: events[c].to_numpy(dtype=object, na_value=None) for c in events.columns}
    return [dict(zip(cols, vals)) for vals in zip(*cols.values())]


def _frame(rows: list[dict], columns: list[str], nullable: bool = False) -> pd.DataFrame:
    df = pd.DataFrame(rows, columns=columns)
    for col, dtype in _DTYPES.items():
        if col in df.columns:
            df[col] = df[col].astype(_NULLABLE.get(dtype, dtype) if nullable else dtype)
    # A column without a fixed dtype that no row fills (e.g. the G3-only ``basis``/``measurer`` in a loss log
    # holding only G1 rows) comes out of pandas as all-NaN float64, i.e. Arrow ``double``, and then clashes
    # with the ``string`` schema of scenarios where it is filled. Make it all-None object (Arrow ``null``),
    # which the builder writes with its canonical type.
    for col in df.columns:
        if col not in _DTYPES and df[col].dtype.kind == "f" and df[col].isna().all():
            df[col] = pd.Series([None] * len(df), index=df.index, dtype=object)
    return df


class _NodeIds:
    """Simulator node names (``n<v>``, ``<v>`` or the graph label itself) -> graph node and per-scenario uid."""

    def __init__(self, graph: nx.Graph, rng: np.random.Generator, node_uid: Mapping | None = None):
        self.nodes = sorted(graph.nodes, key=lambda v: (str(type(v)), v))
        if node_uid is None:
            width = max(2, len(str(len(self.nodes) - 1)))
            perm = rng.permutation(len(self.nodes))
            self.uid = {v: f"u{int(p):0{width}d}" for v, p in zip(self.nodes, perm)}
        else:
            missing = [v for v in self.nodes if v not in node_uid]
            if missing:
                raise ValueError(f"node_uid has no uid for graph nodes {missing}")
            self.uid = {v: str(node_uid[v]) for v in self.nodes}
            if len(set(self.uid.values())) != len(self.nodes):
                raise ValueError("node_uid must give every graph node a distinct uid")
        self._by_name: dict[Any, Any] = {}
        for v in self.nodes:
            self._by_name[v] = v
            self._by_name[str(v)] = v
            self._by_name[f"n{v}"] = v

    def graph_node(self, name: Any) -> Any:
        if name is None:
            return None
        key = int(name) if isinstance(name, (np.integer,)) else name
        if key not in self._by_name:
            raise KeyError(f"event log names node {name!r}, which is not in scenario['graph']")
        return self._by_name[key]

    def to_uid(self, name: Any) -> str | None:
        return None if name is None else self.uid[self.graph_node(name)]

    def route_to_uids(self, route: Any) -> str | None:
        if route is None:
            return None
        parts = route.split("-") if isinstance(route, str) else list(route)
        return "-".join(self.to_uid(p) for p in parts if p != "")

    def table(self) -> pd.DataFrame:
        return pd.DataFrame([{"view": "G0", "node": f"n{v}", "graph_node": v, "node_uid": self.uid[v]}
                             for v in self.nodes], columns=NODE_MAP_COLUMNS)


def _controller_node(graph: nx.Graph, ids: _NodeIds, controller: Any) -> Any:
    if controller is None or controller == "center":
        return min(nx.center(graph), key=lambda v: (str(type(v)), v))
    return ids.graph_node(controller)


def _per_hop_ps(link_length_km: float) -> float:
    return link_length_km * 1e3 / C_FIBER_M_PER_S * PS


def _delays_ps(graph: nx.Graph, controller: Any, link_length_km: float) -> dict[Any, int]:
    """Fibre propagation delay (ps) from every reachable node to the controller: hops * L / c."""
    hops = nx.single_source_shortest_path_length(graph, controller)
    per_hop_ps = _per_hop_ps(link_length_km)
    return {v: int(round(h * per_hop_ps)) for v, h in hops.items()}


def _correlator(corr: str, basis_idx: int) -> float:
    vals = [float(x) for x in str(corr).split(",")]
    if len(vals) != 3:
        raise ValueError(f"g0_correlators must be 'xx,yy,zz', got {corr!r}")
    return vals[basis_idx]


def _streams(rng: np.random.Generator) -> tuple[np.random.Generator, ...]:
    """Independent child streams: node permutation, G3 draws, G1 loss, G3 loss (see the module docstring)."""
    return tuple(np.random.default_rng(int(s)) for s in rng.integers(0, 2**63 - 1, size=4, dtype=np.int64))


def _link_length_km(scenario: Mapping) -> float:
    """``scenario['link_length_km']``, or ``hardware.params.link_length_km`` of a resolved spec."""
    if "link_length_km" in scenario:
        return float(scenario["link_length_km"])
    try:
        return float(scenario["hardware"]["params"]["link_length_km"])
    except (KeyError, TypeError):
        raise KeyError("scenario needs 'link_length_km' (or hardware.params.link_length_km of a resolved "
                       "spec)") from None


def observation_levels(observation: Mapping) -> list[tuple[str, dict]]:
    """Single-level ``obs`` dicts of an observation block, each with a tag naming it.

    ``observation`` is a resolved spec's ``observation`` block (lists of levels, see
    :func:`qra.framework.spec.expand_campaign`) or a block of scalars. Levels are the cartesian product
    ``collection_delay_ps x loss x g3_budget`` in listed order; the tag is ``d<delay>_l<loss>_b<budget>``
    (e.g. ``d0_l0.01_b0.05``). Export every level of one scenario with the same ``rng`` seed (common random
    numbers) and keep the tables apart with :func:`level_tables`.
    """
    def levels(key: str, default: Any) -> list:
        v = observation.get(key, default)
        return list(v) if isinstance(v, (list, tuple, np.ndarray)) else [v]

    out = []
    for d, loss, budget in itertools.product(levels("collection_delay_ps", 0), levels("loss", 0.0),
                                             levels("g3_budget", 0.0)):
        obs = {"controller": observation.get("controller", "center"), "collection_delay_ps": int(d),
               "loss": float(loss), "g3_budget": float(budget)}
        out.append((f"d{int(d)}_l{float(loss):g}_b{float(budget):g}", obs))
    return out


def level_tables(tables: Mapping[str, pd.DataFrame], tag: str) -> dict[str, pd.DataFrame]:
    """Tables of :func:`export_views` renamed ``<name>__<tag>`` so that several observation levels of one
    scenario can be written side by side (``builder.write_dataset`` keys tables by name). ``g0_node_map``
    keeps its name: it is the same for every level exported with the same ``rng`` seed or ``node_uid``."""
    return {name if name == NODE_MAP_TABLE else f"{name}__{tag}": df for name, df in tables.items()}


def export_views(events: pd.DataFrame, scenario: Mapping, obs: Mapping, rng: np.random.Generator | int | None,
                 node_uid: Mapping | None = None) -> dict[str, pd.DataFrame]:
    """Build the G1/G2/G3 views of one scenario, at one observation level, from its G0 event log.

    ``scenario`` needs ``graph`` (networkx graph whose nodes are the simulator's ``v`` in ``n<v>``; a resolved
    spec holds none, so the caller adds it) and ``link_length_km`` (or, for a resolved spec,
    ``hardware.params.link_length_km``). ``obs`` is one observation level: ``controller`` (node name, or
    ``"center"``: the lowest-labelled node of minimum eccentricity), ``collection_delay_ps`` (default 0),
    ``loss`` (telemetry loss probability of G1 and G3 reports, default 0) and ``g3_budget`` (probability that
    a pair observed as delivered is measured, default 0); expand a resolved spec's lists of levels with
    :func:`observation_levels`. ``node_uid`` (graph node -> uid, e.g. the map given to
    ``attacks.truth_table``) replaces the drawn node permutation.

    Returns ``g1_controller``, ``g2_node``, ``g3_measurement`` (views) and the G0 tables ``g0_node_map`` and
    ``g0_loss_log``. Deterministic for a fixed ``rng``.
    """
    rng = rng if isinstance(rng, np.random.Generator) else np.random.default_rng(rng)
    perm_rng, g3_rng, g1_loss_rng, g3_loss_rng = _streams(rng)
    for key in OBS_KEYS:
        if isinstance(obs.get(key), (list, tuple, np.ndarray)):
            raise TypeError(f"obs[{key!r}] = {obs[key]!r} is a list of levels; export_views takes one level "
                            "(expand a resolved 'observation' block with observation_levels())")
    if "graph" not in scenario:
        raise KeyError("scenario needs 'graph': the networkx graph the simulation ran on (a resolved spec "
                       "holds none)")
    graph: nx.Graph = scenario["graph"]
    link_length_km = _link_length_km(scenario)
    collection_delay_ps = int(obs.get("collection_delay_ps", 0) or 0)
    loss = float(obs.get("loss", 0.0) or 0.0)
    g3_budget = float(obs.get("g3_budget", 0.0) or 0.0)
    if not 0.0 <= loss <= 1.0 or not 0.0 <= g3_budget <= 1.0:
        raise ValueError(f"loss and g3_budget must be probabilities, got {loss} and {g3_budget}")
    if collection_delay_ps < 0 or link_length_km < 0:
        raise ValueError("collection_delay_ps and link_length_km must be non-negative")

    ids = _NodeIds(graph, perm_rng, node_uid)
    controller = _controller_node(graph, ids, obs.get("controller", "center"))
    delay = _delays_ps(graph, controller, link_length_km)
    per_hop_ps = _per_hop_ps(link_length_km)

    rows = _records(events)
    req_src: dict[int, Any] = {}
    req_dst: dict[int, Any] = {}
    for r in rows:
        if r.get("kind") == "REQUEST_ISSUED" and _get(r, "request_id") is not None:
            rid = int(r["request_id"])
            if _get(r, "src") is not None:
                req_src[rid] = ids.graph_node(_get(r, "src"))
            if _get(r, "dst") is not None:
                req_dst[rid] = ids.graph_node(_get(r, "dst"))

    def source_node(r: dict) -> Any:
        node = _get(r, "node")
        if node is not None:
            return ids.graph_node(node)
        rid = _get(r, "request_id")
        return req_src.get(int(rid)) if rid is not None else None

    # ---- G3: one destructive measurement per sampled pair observed as delivered (drawn before G1 to flag
    # consumption). Eligibility uses the observed outcome only; the pair's true state only sets the parity.
    known_success: dict[int, tuple[int, Any]] = {}      # rid -> (t of the first observed SUCCESS, its node)
    deliveries: dict[int, list[dict]] = {}
    for r in rows:
        rid = _get(r, "request_id")
        if rid is None:
            continue
        rid, t = int(rid), int(r["t_ps"])
        if r.get("kind") == "OUTCOME_KNOWN" and _get(r, "outcome") == "SUCCESS":
            if rid not in known_success or t < known_success[rid][0]:
                known_success[rid] = (t, source_node(r))
        elif r.get("kind") == "DELIVERY":
            deliveries.setdefault(rid, []).append(r)
    eligible = sorted(known_success, key=lambda rid: (known_success[rid][0], rid))
    draws = g3_rng.random((len(eligible), 3))            # sample, basis, parity: fixed draws per pair
    g3_lost = g3_loss_rng.random(len(eligible)) < loss

    def endpoints(rid: int) -> tuple[Any, Any]:
        dels = deliveries.get(rid, [])
        if any(_get(d, "g0_correlators") is None for d in dels):
            raise ValueError(f"DELIVERY row of request {rid} has no g0_correlators (needed by the G3 service)")
        src = req_src.get(rid, known_success[rid][1])
        dst = req_dst.get(rid)
        if dst is None:
            others = {ids.graph_node(x) for d in dels for x in (_get(d, "node"), _get(d, "peer"))
                      if x is not None} - {src}
            dst = others.pop() if len(others) == 1 else None
        if src is None or dst is None:
            raise ValueError(f"cannot place both endpoints of request {rid} (no REQUEST_ISSUED src/dst)")
        for v in (src, dst):
            if v not in delay:
                raise ValueError(f"endpoint {v!r} of request {rid} cannot reach controller {controller!r}")
        return src, dst

    g3_rows: list[dict] = []
    g3_loss_rows: list[dict] = []
    consumed: set[int] = set()
    hops: dict[tuple, int] = {}
    for rid, (u_sample, u_basis, u_parity), is_lost in zip(eligible, draws, g3_lost):
        if g3_budget <= 0.0:
            break
        src, dst = endpoints(rid)                         # checked for every eligible pair, sampled or not
        if not u_sample < g3_budget:
            continue
        dels = deliveries.get(rid, [])
        last = max(dels, key=lambda d: int(d["t_ps"])) if dels else None
        b = min(int(u_basis * len(BASES)), len(BASES) - 1)
        corr = _correlator(_get(last, "g0_correlators"), b) if last is not None else 0.0
        p_plus = min(1.0, max(0.0, (1.0 + corr) / 2.0))
        parity = 1 if u_parity < p_plus else -1
        # the source orders the measurement once it knows the outcome and both endpoints hold the pair; the
        # far endpoint measures when the order reaches it; both bits must then reach the controller
        t_order = max(known_success[rid][0], int(last["t_ps"]) if last is not None else 0)
        if (src, dst) not in hops:
            hops[(src, dst)] = nx.shortest_path_length(graph, src, dst)
        t_meas = t_order + int(round(hops[(src, dst)] * per_hop_ps))
        t_avail = max(t_order + delay[src], t_meas + delay[dst]) + collection_delay_ps
        consumed.add(rid)
        out = {"view": "G3", "kind": "QUANTUM_MEASUREMENT", "request_id": rid, "pair_id": len(consumed) - 1,
               "observer": "controller", "source": ids.uid[src], "trust": "measured", "measurer": "endpoints",
               "basis": BASES[b], "outcome_parity": parity, "t_event_ps": t_meas, "t_measured_ps": t_meas,
               "t_available_ps": t_avail, "cost_pairs": 1}
        if is_lost:
            g3_loss_rows.append({**out, "view": "G0", "lost_from": "G3", "missing_reason": "telemetry_loss"})
        else:
            g3_rows.append(out)

    # ---- G1: controller observations, delayed and lossy
    g1_all: list[dict] = []
    for r in rows:
        kind = r.get("kind")
        if kind not in G1_KINDS:
            continue
        src_node = source_node(r)
        t = int(r["t_ps"])
        rid = _get(r, "request_id")
        out = {"view": "G1", "kind": kind, "request_id": rid, "observer": "controller",
               "source": None if src_node is None else ids.uid[src_node],
               "trust": "possibly_compromised" if kind == "SWAP" else "trusted",
               "t_event_ps": t, "t_available_ps": None,
               "node_uid": ids.to_uid(_get(r, "node")), "peer_uid": ids.to_uid(_get(r, "peer")),
               "src_uid": None, "dst_uid": None, "route_uids": None, "approved": None,
               "reported_success": None, "outcome": None, "latency_ps": None, "consumed_by_measurement": None}
        if kind == "REQUEST_ISSUED":
            out.update(src_uid=ids.to_uid(_get(r, "src")), dst_uid=ids.to_uid(_get(r, "dst")),
                       route_uids=ids.route_to_uids(_get(r, "route")))
        elif kind == "RSVP_RESULT":
            out["approved"] = _get(r, "approved")
        elif kind == "SWAP":
            out["reported_success"] = _get(r, "reported_success")
        else:  # OUTCOME_KNOWN
            out.update(outcome=_get(r, "outcome"), latency_ps=_get(r, "latency_ps"),
                       consumed_by_measurement=rid is not None and int(rid) in consumed)
        if src_node in delay:
            out["t_available_ps"] = t + delay[src_node] + collection_delay_ps
        g1_all.append(out)

    lost = g1_loss_rng.random(len(g1_all)) < loss
    g1_rows: list[dict] = []
    loss_rows: list[dict] = []
    for out, is_lost in zip(g1_all, lost):
        if out["t_available_ps"] is None:
            reason = "unknown_source" if out["source"] is None else "unreachable"
        else:
            reason = "telemetry_loss" if is_lost else None
        if reason is None:
            g1_rows.append(out)
        else:
            loss_rows.append({**out, "view": "G0", "lost_from": "G1", "missing_reason": reason})

    # ---- G2: node-local records, available immediately at the observing node
    g2_rows: list[dict] = []
    seen_local: set[tuple] = set()

    def local(kind: str, rid: Any, t: int, at: Any, peer: Any, source: Any, trust: str, **extra: Any) -> None:
        at_uid, peer_uid = ids.to_uid(at), ids.to_uid(peer)
        key = (kind, rid, t, at_uid, peer_uid)
        if at_uid is None or key in seen_local:
            return
        seen_local.add(key)
        g2_rows.append({"view": "G2", "kind": kind, "request_id": rid, "observer": f"node:{at_uid}",
                        "source": ids.to_uid(source), "trust": trust, "t_event_ps": t, "t_available_ps": t,
                        "node_uid": at_uid, "peer_uid": peer_uid, "n_attempts": None, "label_fidelity": None,
                        "reported_success": None, "meas_bits": None, **extra})

    for r in rows:
        kind = r.get("kind")
        t, rid = int(r["t_ps"]), _get(r, "request_id")
        node, peer = _get(r, "node"), _get(r, "peer")
        if kind == "EG_HERALD":
            fields = {"n_attempts": _get(r, "n_attempts"), "label_fidelity": _get(r, "label_fidelity")}
            local(kind, rid, t, node, peer, node, "local", **fields)
            if peer is not None:
                local(kind, rid, t, peer, node, peer, "local", **fields)
        elif kind == "SWAP":
            local(kind, rid, t, node, peer, node, "local",
                  reported_success=_get(r, "reported_success"), meas_bits=_get(r, "meas_bits"))
        elif kind == "SWAP_RESULT_RECEIVED":
            local(kind, rid, t, node, peer, peer, "possibly_compromised",
                  reported_success=_get(r, "reported_success"))

    g1 = _frame(g1_rows, G1_COLUMNS).sort_values(["t_available_ps", "t_event_ps"], kind="stable")
    g2 = _frame(g2_rows, G2_COLUMNS).sort_values(["t_available_ps", "observer"], kind="stable")
    g3 = _frame(g3_rows, G3_COLUMNS).sort_values(["t_available_ps", "pair_id"], kind="stable")
    views = {"g1_controller": g1.reset_index(drop=True), "g2_node": g2.reset_index(drop=True),
             "g3_measurement": g3.reset_index(drop=True)}
    for name, df in views.items():
        leaked = [c for c in df.columns if str(c).startswith("g0_")]
        if leaked:
            raise AssertionError(f"view {name} carries ground-truth columns {leaked}")
    return {**views, NODE_MAP_TABLE: ids.table(),
            LOSS_TABLE: _frame(loss_rows + g3_loss_rows, LOSS_COLUMNS, nullable=True)}
