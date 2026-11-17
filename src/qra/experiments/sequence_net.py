"""SeQUeNCe network experiments (levels B and C): topology builder, request controller, delivery app.

A *request* is one SeQUeNCe reservation (memory_size = 1) between two routers over a fixed time
window. Requests are issued sequentially in non-overlapping slots (as in the original model, where
requests are processed one at a time). Outcome categories, all mutually exclusive:

* ``SUCCESS``   an end-to-end pair was delivered: both end memories point at each other in their
                resource managers *and* the delivered state has been read and recorded;
* ``FAIL_SWAP`` the swap-failure budget of the request was exhausted (aligned with the original's
                "attempts per request"); ``n_fail_natural`` / ``n_fail_malicious`` give the causes;
* ``TIMEOUT``   the window closed without delivery (e.g. dropped control messages, slow generation);
* ``REJECTED``  RSVP could not reserve memories along the path (resource unavailability);
* ``NO_ROUTE``  source and destination are disconnected.

Elementary-pair generation, swapping and Pauli corrections are executed by SeQUeNCe protocols
(qra subclasses); the controller only *observes* them and tears a reservation down when the
request ends. It never marks a request successful without reading a delivered quantum state.

Options of ``RunSpec`` (docs/ids/07_implementation_contracts.md, Front B; all off by default, and the
defaults reproduce the stored scenarios bit for bit):

* ``signalling``: ``"omniscient"`` (default) decides an outcome at the instant of the physical event and
  tears the reservation down on every path node at once (audit finding F12/M6). ``"causal"``: the outcome
  reaches the request's source after the fibre delay d(a, b) = shortest-path hops * L / c (the delay of the
  classical channels, ``signal_delay_ps``): a swap failure at R at t is known at t + d(R, src) and the
  swap-failure budget counts the failures *known* at the source; a delivery is known at t + d(dst, src),
  t being the instant both ends have confirmed (whichever end confirms last); RSVP results arrive
  by message and the window timeout is local (no delay). Each path node is torn down at
  t_known + d(src, node). Physical events keep happening until the teardown reaches a node; per-request
  counters (swaps, generation, failures) cover the physical events up to t_known, and the delivered state
  (``del_*``, ``latency_ps``) is the first one delivered, even if the source declares another outcome first
  (e.g. TIMEOUT while the delivery news travels). Adds ``t_outcome_known_ps`` and ``latency_known_ps``
  (= t_outcome_known_ps - t_start for SUCCESS, the counterpart of ``latency_ps``) to the request stats;
* ``issue_times_ps``: explicit issue instants (concurrent traffic); each request keeps its own setup time and
  window, and RSVP rejects a request whose memories are already reserved (outcome REJECTED);
* ``routes``: explicit route of each request (``None`` entries keep the hop-count route). The RSVP request is
  forwarded along it (source routing through the normal reservation interface); the executed path is checked
  against it after the run (``RouteMismatch``);
* ``benign_faults``: benign fault episodes for IDS controls, each ``dict(node, kind, prob, t_on_ps, t_off_ps,
  seed)``: ``kind="swap_fail"`` makes a swap at ``node`` fail with probability ``prob`` (all requests, reported
  as an ordinary failure), ``kind="gate_depol"`` applies a two-qubit depolarizing channel of probability
  ``prob`` before the BSM at ``node``. Their draws use a dedicated generator; ``ctrl.benign_log`` records every
  swap at a faulty node during its episode;
* ``attack_start_ps`` / ``attack_end_ps``: policies are consulted only inside [start, end);
* ``record_events``: ``ctrl.event_log`` holds one dict per event with exactly the keys ``EVENT_KEYS`` (G0
  event-log contract, ground truth only in ``g0_*`` keys), sorted by time. Recording changes no result.
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from typing import Any

import networkx as nx
import numpy as np
from sequence.app.app import App
from sequence.constants import DENSITY_MATRIX_FORMALISM, SPEED_OF_LIGHT
from sequence.kernel.event import Event
from sequence.kernel.process import Process
from sequence.topology.router_net_topo import RouterNetTopo

from ..attacks.qbha import QBHAPolicy
from ..monitoring.detectors import correlators
from ..physical.noise import NoiseModel
from ..physical.params import HardwareProfile
from ..quantum.bell import summarize
from ..quantum.probe import pair_density
from ..quantum.protocols import configure_generation, reservation_of, use_qra_protocols
from ..routing.hops import HopRouting

PS = 10**12

SIGNALLING_MODES = ("omniscient", "causal")
BENIGN_KINDS = ("swap_fail", "gate_depol")
# G0 event log (docs/ids/07_implementation_contracts.md): every row has exactly these keys (absent -> None);
# ground truth only in the g0_* keys
EVENT_KINDS = ("REQUEST_ISSUED", "RSVP_RESULT", "EG_HERALD", "SWAP", "SWAP_RESULT_RECEIVED", "DELIVERY",
               "OUTCOME_KNOWN", "TEARDOWN")
EVENT_KEYS = ("t_ps", "kind", "request_id", "node", "peer", "src", "dst", "route", "approved", "n_attempts",
              "label_fidelity", "reported_success", "meas_bits", "outcome", "latency_ps",
              "g0_natural_success", "g0_decided", "g0_executed", "g0_stage", "g0_f_phi_plus", "g0_concurrence",
              "g0_correlators", "g0_outcome_true")


def _lazy_log_strings() -> None:
    """Performance-only patch: SeQUeNCe builds log strings eagerly (f-strings in logger.info) even when
    logging is off; ~25 % of Level-C runtime went into Reservation/ResourceManagerMessage.__str__.
    When INFO logging is disabled these return a short constant. __eq__/__hash__ do not use __str__."""
    import logging

    from sequence.network_management.reservation import Reservation
    from sequence.resource_management.resource_manager import ResourceManagerMessage
    from sequence.utils import log as seq_log
    for cls in (Reservation, ResourceManagerMessage):
        if getattr(cls, "_qra_lazy", False):
            continue
        full = cls.__str__

        def lazy(self, _full=full, _name=cls.__name__):
            return _full(self) if seq_log.logger.isEnabledFor(logging.INFO) else _name
        cls.__str__ = lazy
        cls._qra_lazy = True


_lazy_log_strings()


def node_name(v) -> str:
    return f"n{v}"


def node_index(name: str) -> int:
    return int(name[1:])


USEFUL_MARGIN = 1e-9


def is_useful(f_phi_plus: float, threshold: float = 0.5) -> bool:
    """Delivered pair counts as useful only if F(Phi+) is strictly above the threshold.

    F = 0.5 is reachable by separable states, so the boundary itself is excluded (with a numerical margin;
    audit finding M1: F = 0.49999999999999994 was excluded only by rounding).
    """
    return f_phi_plus > threshold + USEFUL_MARGIN


# ---------------------------------------------------------------------------------------------
# Topology
# ---------------------------------------------------------------------------------------------
def edge_seed(seed: int, u, v) -> int:
    """Per-link seed that does not depend on which subset of links is instantiated."""
    a, b = sorted((u, v))
    return (seed * 1_000_003 + a * 7919 + b * 104_729) % (2**31 - 1)


def signal_delay_ps(hops: int, link_length_km: float) -> int:
    """Classical propagation delay over `hops` fibre links (shortest fibre distance / c); 0 at the same node.

    The delay of the classical channels built by ``build_topology`` and of causal signalling.
    """
    if hops <= 0:
        return 0
    L_m = link_length_km * 1e3
    return max(1, int(round(hops * L_m / SPEED_OF_LIGHT)))


def build_topology(graph: nx.Graph, hw: HardwareProfile, seed: int, used_edges=None,
                   cc_pairs=None) -> RouterNetTopo:
    """SeQUeNCe topology for `graph`.

    used_edges: optional subset of links to instantiate (BSM station + channels). Requests are served
        sequentially, so links that no route uses never generate entanglement; omitting them changes
        nothing but construction cost. cc_pairs: optional subset of router pairs that need a classical
        channel (all pairs on a common route). Delays always use the full graph's hop distances.
    """
    L_m = hw.link_length_km * 1e3
    alpha_db_per_m = hw.attenuation_db_per_km / 1e3
    # fast generation never simulates photons; its model neglects dark counts analytically (10 Hz x 150 ps
    # ~ 1.5e-9 per detection window), so SeQUeNCe's self-perpetuating dark-count process is disabled there
    dark = 0.0 if hw.generation_model == "fast" else hw.dark_count_hz
    det = {"efficiency": hw.detector_efficiency, "dark_count": dark,
           "time_resolution": hw.time_resolution_ps, "count_rate": 1e12}
    templates = {
        "router": {
            "MemoryArray": {"fidelity": hw.raw_fidelity, "efficiency": hw.memory_efficiency,
                            "frequency": hw.memory_frequency_hz, "coherence_time": hw.memory_cutoff_s,
                            "wavelength": 1550},
            "EntanglementSwapping": {"swapping_success_prob": hw.swap_success_prob,
                                     "swapping_degradation": 1.0},
        },
        "bsm": {"SingleAtomBSM": {"detectors": [dict(det), dict(det)]}},
    }
    nodes = [{"name": node_name(v), "type": "QuantumRouter", "seed": seed * 1000 + i,
              "memo_size": hw.memo_size, "template": "router"} for i, v in enumerate(sorted(graph.nodes))]
    qconn, cconn = [], []
    edges = sorted(tuple(sorted(e)) for e in (graph.edges if used_edges is None else used_edges))
    for (u, v) in edges:
        qconn.append({"node1": node_name(u), "node2": node_name(v), "attenuation": alpha_db_per_m,
                      "distance": L_m, "type": "meet_in_the_middle", "seed": edge_seed(seed, u, v),
                      "template": "bsm"})
    # classical control plane, delay = shortest fibre distance / c
    hops = dict(nx.all_pairs_shortest_path_length(graph))
    if cc_pairs is None:
        names = sorted(graph.nodes)
        cc_pairs = [(a, b) for i, a in enumerate(names) for b in names[i + 1:] if b in hops[a]]
    pairs = set(tuple(sorted(pq)) for pq in cc_pairs) | set(edges)
    for a, b in sorted(pairs):
        cconn.append({"node1": node_name(a), "node2": node_name(b),
                      "delay": signal_delay_ps(hops[a][b], hw.link_length_km)})
    config = {"is_parallel": False, "stop_time": 10**23, "formalism": DENSITY_MATRIX_FORMALISM,
              "templates": templates, "nodes": nodes, "qconnections": qconn, "cconnections": cconn}
    return RouterNetTopo(config)


def install_hop_routing(topo: RouterNetTopo, graph: nx.Graph, routing: HopRouting) -> None:
    for router in topo.get_nodes_by_type(RouterNetTopo.QUANTUM_ROUTER):
        v = int(router.name[1:])
        rp = router.network_manager.get_routing_protocol()
        for dst, nh in routing.forwarding_table(v).items():
            rp.update_forwarding_rule(node_name(dst), node_name(nh))


# ---------------------------------------------------------------------------------------------
# Requests and bookkeeping
# ---------------------------------------------------------------------------------------------
@dataclass
class Request:
    rid: int
    src: Any
    dst: Any
    t_issue: int
    t_start: int
    t_end: int
    route: list | None
    stats: dict = field(default_factory=dict)
    reservation: Any = None
    done: bool = False                # outcome decided (known at the source in causal signalling)
    true_outcome: str | None = None   # first terminal physical event, judged without signalling delay
    known_fails: int = 0              # causal signalling: swap failures known at the source


@dataclass
class BenignFault:
    """A benign fault episode at one node (``RunSpec.benign_faults``)."""
    node: str
    kind: str                 # "swap_fail" | "gate_depol"
    prob: float
    t_on_ps: int
    t_off_ps: int
    seed: int = 0

    def __post_init__(self):
        if self.kind not in BENIGN_KINDS:
            raise ValueError(f"benign fault kind must be one of {BENIGN_KINDS}, got {self.kind!r}")
        if not 0.0 <= self.prob <= 1.0:
            raise ValueError(f"benign fault probability must be in [0, 1], got {self.prob}")
        self.rng = np.random.default_rng(self.seed)

    def active(self, now: int) -> bool:
        return self.t_on_ps <= now < self.t_off_ps

    def draw(self) -> bool:
        return bool(self.rng.random() < self.prob)


class RouteMismatch(RuntimeError):
    """An explicitly routed request was reserved along another path."""


class QraContext:
    """Attached to the timeline as ``tl.qra_ctx``; receives protocol hooks."""

    def __init__(self, noise: NoiseModel | None, policies: dict[str, QBHAPolicy], controller,
                 benign: dict | None = None):
        self.noise = noise
        self.policies = policies
        self.controller = controller
        self.benign = benign or {}

    def benign_fault(self, node_name_: str):
        """The benign fault episode active at ``node_name_`` now, if any."""
        now = self.controller.tl.now()
        for f in self.benign.get(node_name_, ()):
            if f.active(now):
                return f
        return None

    attack_start_ps: int = 0
    attack_end_ps: int | None = None   # policies are consulted only in [attack_start_ps, attack_end_ps)

    def attack_policy(self, node_name_: str):
        now = self.controller.tl.now()
        if now < self.attack_start_ps:
            return None
        if self.attack_end_ps is not None and now >= self.attack_end_ps:
            return None
        return self.policies.get(node_name_)

    def pre_swap(self, proto):
        if self.noise is None:
            return
        tl = proto.owner.timeline
        now = tl.now()
        for m in (proto.left_memo, proto.right_memo):
            self.noise.decohere(m, now)
            remote = tl.get_entity_by_name(m.entangled_memory["memo_id"])
            if remote is not None:
                self.noise.decohere(remote, now)

    def on_generation(self, proto, success: bool):
        self.controller.on_generation(proto, success)

    def on_swap(self, proto, decision):
        self.controller.on_swap(proto, decision)

    def on_swap_b_received(self, proto, src, msg):
        self.controller.on_swap_result_received(proto, src, msg)

    def on_swap_b(self, proto, src, msg):
        self.controller.on_swap_b(proto, src, msg)


class DeliveryApp(App):
    def __init__(self, node, controller):
        super().__init__(node)
        self.controller = controller

    def get_memory(self, info):
        self.controller.on_memory(self.node, info)

    def get_reservation_result(self, reservation, result):
        self.controller.on_reservation(reservation, result)

    def get_other_reservation(self, reservation):
        pass


class RequestController:
    def __init__(self, topo: RouterNetTopo, graph: nx.Graph, requests: list[Request],
                 swap_failure_budget: int | None = 2, target_label_fidelity: float = 1e-3,
                 fidelity_threshold: float = 0.5, signalling: str = "omniscient", link_length_km: float = 1.0,
                 record_events: bool = False, concurrent: bool = False):
        if signalling not in SIGNALLING_MODES:
            raise ValueError(f"signalling must be one of {SIGNALLING_MODES}, got {signalling!r}")
        self.topo = topo
        self.tl = topo.get_timeline()
        self.graph = graph
        self.requests = {r.rid: r for r in requests}
        self.budget = swap_failure_budget
        self.target_label_fidelity = target_label_fidelity
        self.fidelity_threshold = fidelity_threshold
        self.causal = signalling == "causal"
        self.link_length_km = link_length_km
        self.record_events = record_events
        self.concurrent = concurrent     # requests may overlap in time: find a delivery's request by reservation
        self.routers = {r.name: r for r in topo.get_nodes_by_type(RouterNetTopo.QUANTUM_ROUTER)}
        self.all_nodes = sorted(list(self.routers.values()) + list(topo.get_nodes_by_type(RouterNetTopo.BSM_NODE)),
                                key=lambda nd: nd.name)
        self.reseed_modulo = None
        self.base_seed = 0
        self.swap_log: list[dict] = []
        self.benign_log: list[dict] = []   # swaps at a node with an active benign fault (RunSpec.benign_faults)
        self.event_log: list[dict] = []
        self._hops: dict = {}
        self._eg_attempts: dict = {}     # (rid, link) -> failed attempts since the last herald (event log)
        for r in requests:
            r.stats = dict(rid=r.rid, src=r.src, dst=r.dst,
                           route=None if r.route is None else "-".join(map(str, r.route)),
                           hops=None if r.route is None else len(r.route) - 1,
                           approved=None, outcome=None, t_issue=r.t_issue, t_start=r.t_start,
                           t_end=r.t_end, t_done=None, latency_ps=None, path=None,
                           eg_success=0, eg_fail=0, swaps=0, swaps_ok=0, n_fail_natural=0,
                           n_fail_malicious=0, triggered=0, eligible_swaps=0, esb_accept=0,
                           esb_reject=0, delivered=0)
            if self.causal:
                r.stats.update(t_outcome_known_ps=None, latency_known_ps=None)
            if r.route is None:
                r.stats["outcome"] = "NO_ROUTE"
                r.done = True
                r.true_outcome = "NO_ROUTE"
                if self.causal:
                    r.stats["t_outcome_known_ps"] = r.t_issue   # the source's own routing table
                if self.record_events:
                    self._log_issue(r, t=r.t_issue)
                    self._log_outcome(r, t=r.t_issue)
                continue
            self.tl.schedule(Event(r.t_issue, Process(self, "issue", [r.rid])))
            self.tl.schedule(Event(r.t_end + 1, Process(self, "close", [r.rid])))

    # -- signalling ---------------------------------------------------------------------------
    def delay_ps(self, a, b) -> int:
        """Classical signalling delay between graph nodes a and b (shortest-path hops * L / c, 0 if a == b)."""
        if a not in self._hops:
            self._hops[a] = nx.single_source_shortest_path_length(self.graph, a)
        return signal_delay_ps(self._hops[a][b], self.link_length_km)

    def max_signal_delay_ps(self) -> int:
        """Longest delay causal signalling may add after a request's window (0 in omniscient mode)."""
        if not self.causal:
            return 0
        return max((self.delay_ps(r.src, v) for r in self.requests.values() if r.route for v in r.route),
                   default=0)

    def _notify(self, t_event: int, at, r: Request, method: str) -> None:
        """Deliver news of an event that happened at graph node `at` to the request's source."""
        delay = self.delay_ps(at, r.src)
        if delay == 0:
            getattr(self, method)(r.rid)
        else:
            self.tl.schedule(Event(t_event + delay, Process(self, method, [r.rid])))

    def swap_failure_known(self, rid):
        r = self.requests[rid]
        if r.done:
            return
        r.known_fails += 1
        if r.known_fails >= self.budget:
            self._finish(r, "FAIL_SWAP")

    def delivery_known(self, rid):
        self._finish(self.requests[rid], "SUCCESS")

    def _true(self, r: Request, outcome: str) -> None:
        if r.true_outcome is None:
            r.true_outcome = outcome

    # -- G0 event log ---------------------------------------------------------------------------
    def _log(self, kind: str, rid, node: str | None, t: int | None = None, **fields) -> None:
        row = dict.fromkeys(EVENT_KEYS)
        row.update(t_ps=int(self.tl.now() if t is None else t), kind=kind, request_id=rid, node=node)
        assert set(fields) <= set(EVENT_KEYS), set(fields) - set(EVENT_KEYS)
        row.update(fields)
        self.event_log.append(row)

    def _log_issue(self, r: Request, t: int | None = None) -> None:
        self._log("REQUEST_ISSUED", r.rid, node_name(r.src), t=t, peer=node_name(r.dst), src=node_name(r.src),
                  dst=node_name(r.dst), route=r.stats["route"])

    def _log_outcome(self, r: Request, t: int | None = None) -> None:
        t_known = self.tl.now() if t is None else t
        self._log("OUTCOME_KNOWN", r.rid, node_name(r.src), t=t_known, peer=node_name(r.dst),
                  outcome=r.stats["outcome"], latency_ps=int(t_known - r.t_issue),
                  g0_outcome_true=r.true_outcome or r.stats["outcome"])

    def _log_generation(self, r: Request, proto, success: bool) -> None:
        if not proto.primary:     # each heralded pair is reported by both ends: log it once (primary side)
            return
        key = (r.rid, frozenset((proto.owner.name, proto.remote_node_name)))
        if not success:
            self._eg_attempts[key] = self._eg_attempts.get(key, 0) + 1
            return
        self._log("EG_HERALD", r.rid, proto.owner.name, peer=proto.remote_node_name,
                  n_attempts=self._eg_attempts.pop(key, 0) + 1, label_fidelity=float(proto.memory.fidelity))

    # -- lifecycle --------------------------------------------------------------------------
    def issue(self, rid):
        r = self.requests[rid]
        if self.record_events:
            self._log_issue(r)
        if self.reseed_modulo:
            # common random numbers: every node's generator restarts from (run seed, request index mod K),
            # so the same request sees the same physical randomness in the baseline and attack epochs
            for i, node in enumerate(self.all_nodes):
                node.set_seed(int((self.base_seed * 1_000_003 + (rid % self.reseed_modulo) * 7919 + i * 104_729)
                                  % (2**31 - 1)))
        node = self.routers[node_name(r.src)]
        node.reserve_net_resource(node_name(r.dst), r.t_start, r.t_end, 1, self.target_label_fidelity,
                                  1, rid)

    def on_reservation(self, reservation, result):
        r = self.requests.get(reservation.identity)
        if r is None:
            return
        r.reservation = reservation
        r.stats["approved"] = bool(result)
        if self.record_events:   # the RSVP result reaches the source by message: causal in both modes
            self._log("RSVP_RESULT", r.rid, node_name(r.src), peer=node_name(r.dst), approved=bool(result))
        if result:
            r.stats["path"] = "-".join(p[1:] for p in reservation.path) if reservation.path else None
        else:
            self._true(r, "REJECTED")
            self._finish(r, "REJECTED")

    def close(self, rid):
        r = self.requests[rid]
        if not r.done:   # the window is timed at the source: no signalling delay
            outcome = "TIMEOUT" if r.stats["approved"] else "REJECTED"
            self._true(r, outcome)
            self._finish(r, outcome)

    def _finish(self, r: Request, outcome: str):
        if r.done:
            return
        r.done = True
        now = self.tl.now()
        r.stats["outcome"] = outcome
        r.stats["t_done"] = now
        used = r.stats["hops"] if r.stats["delivered"] else 0
        r.stats["pairs_wasted"] = r.stats["eg_success"] - used
        if self.causal:
            r.stats["t_outcome_known_ps"] = now
            if outcome == "SUCCESS":
                r.stats["latency_known_ps"] = now - r.t_start
        if self.record_events:
            self._log_outcome(r)
        if r.reservation is not None and r.stats["approved"]:
            if self.causal:
                # the source's teardown order reaches each path node after the fibre delay
                for nm in (r.reservation.path or []):
                    t = now + self.delay_ps(r.src, node_index(nm))
                    self.tl.schedule(Event(t, Process(self, "teardown_node", [r.rid, nm])))
            else:
                self.tl.schedule(Event(now, Process(self, "teardown", [r.rid])))

    def teardown(self, rid):
        r = self.requests[rid]
        for nm in (r.reservation.path or []):
            self.teardown_node(rid, nm)

    def teardown_node(self, rid, nm: str):
        r = self.requests[rid]
        if self.record_events:
            self._log("TEARDOWN", rid, nm, peer=node_name(r.src))
        self.routers[nm].resource_manager.expire_rules_by_reservation(r.reservation)

    def _req(self, proto):
        res = reservation_of(proto)
        return self.requests.get(getattr(res, "identity", None)) if res is not None else None

    # -- protocol observations ---------------------------------------------------------------
    def on_generation(self, proto, success):
        r = self._req(proto)
        if self.record_events and r is not None:
            self._log_generation(r, proto, success)
        if r is not None and not r.done:
            # each heralded pair is reported by both ends; count it once (primary side)
            if success and proto.primary:
                r.stats["eg_success"] += 1
            elif not success and proto.primary:
                r.stats["eg_fail"] += 1

    def on_generation_attempts(self, proto, n_fail):
        r = self._req(proto)
        if self.record_events and r is not None and proto.primary:
            key = (r.rid, frozenset((proto.owner.name, proto.remote_node_name)))
            self._eg_attempts[key] = self._eg_attempts.get(key, 0) + n_fail
        if r is not None and not r.done:
            r.stats["eg_fail"] += n_fail

    def on_swap(self, proto, decision):
        r = self._req(proto)
        rec = dict(t_ps=self.tl.now(), node=proto.owner.name, request_id=getattr(r, "rid", None),
                   natural_success=proto.natural_success, reported_success=proto.is_success,
                   eligible=getattr(proto, "qbha_eligible", False), triggered=proto.qbha_triggered,
                   stage=proto.qbha_stage, decision=decision)
        self.swap_log.append(rec)
        benign = getattr(proto, "qra_benign", None)
        if benign is not None:
            self.benign_log.append(dict(t_ps=rec["t_ps"], node=rec["node"], request_id=rec["request_id"],
                                        kind=benign[0], hit=bool(benign[1])))
        if self.record_events:
            # peer: the right node, which receives meas_bits; g0_*: what the node did, not what it reports
            nat = proto.natural_success
            self._log("SWAP", rec["request_id"], rec["node"], peer=proto.right_node,
                      reported_success=bool(proto.is_success), meas_bits=getattr(proto, "qra_meas_bits", None),
                      g0_natural_success=None if nat is None else bool(nat), g0_decided=decision is not None,
                      g0_executed=bool(proto.qbha_triggered), g0_stage=proto.qbha_stage)
        if r is None or r.done:
            return
        s = r.stats
        s["swaps"] += 1
        s["eligible_swaps"] += int(rec["eligible"])
        s["triggered"] += int(proto.qbha_triggered)
        if proto.is_success:
            s["swaps_ok"] += 1
        elif proto.qbha_triggered:
            s["n_fail_malicious"] += 1
        else:
            s["n_fail_natural"] += 1
        fails = s["n_fail_natural"] + s["n_fail_malicious"]
        if self.budget is not None and not proto.is_success and fails >= self.budget:
            self._true(r, "FAIL_SWAP")
            if not self.causal:
                self._finish(r, "FAIL_SWAP")
        if self.causal and self.budget is not None and not proto.is_success:
            self._notify(self.tl.now(), node_index(proto.owner.name), r, "swap_failure_known")

    def on_swap_result_received(self, proto, src, msg):
        """A swap result reaches an end of the swapped pair (logged before the correction is applied)."""
        if self.record_events:
            r = self._req(proto)
            self._log("SWAP_RESULT_RECEIVED", getattr(r, "rid", None), proto.owner.name, peer=src,
                      reported_success=bool(msg.fidelity > 0))

    def on_swap_b(self, proto, src, msg):
        r = self._req(proto)
        if r is not None and not r.done:
            ok = msg.fidelity > 0 and proto.memory.entangled_memory["node_id"] is not None
            r.stats["esb_accept" if ok else "esb_reject"] += 1

    def on_memory(self, node, info):
        if info.state not in ("ENTANGLED", "PURIFIED") or info.remote_node is None:
            return
        a, b = int(node.name[1:]), int(info.remote_node[1:])
        r = self._reserved_between(node, info, a, b) if self.concurrent else self._active_between(a, b)
        if r is None or r.stats["delivered"]:   # delivered: causal signalling, news still on its way
            return
        remote_mem = self.tl.get_entity_by_name(info.remote_memo)
        if remote_mem is None or remote_mem.entangled_memory.get("memo_id") != info.memory.name:
            return  # the other end has not confirmed yet
        remote_info = self.routers[info.remote_node].resource_manager.memory_manager.get_info_by_memory(remote_mem)
        if remote_info.state not in ("ENTANGLED", "PURIFIED"):
            return
        noise = self.tl.qra_ctx.noise
        if noise is not None:
            noise.decohere(info.memory, self.tl.now())
            noise.decohere(remote_mem, self.tl.now())
        m_src, m_dst = (info.memory, remote_mem) if a == r.src else (remote_mem, info.memory)
        summ = summarize(pair_density(self.tl, m_src, m_dst))
        s = r.stats
        s.update({f"del_{k}": v for k, v in summ.items()})
        s["del_label_fidelity"] = info.fidelity
        s["delivered"] = 1
        s["latency_ps"] = self.tl.now() - r.t_start
        s["above_threshold"] = int(is_useful(summ["F_phi_plus"], self.fidelity_threshold))
        self._true(r, "SUCCESS")
        if self.record_events:
            corr = correlators(summ["F_phi_plus"], summ["F_phi_minus"], summ["F_psi_plus"], summ["F_psi_minus"])
            self._log("DELIVERY", r.rid, node.name, peer=info.remote_node, label_fidelity=float(info.fidelity),
                      g0_f_phi_plus=float(summ["F_phi_plus"]), g0_concurrence=float(summ["concurrence"]),
                      g0_correlators=",".join(repr(float(c)) for c in corr))
        if self.causal:
            # both ends now hold the pair; the source learns it from dst's confirmation, d(dst, src) later
            # (even when the source itself confirms last: it cannot know dst holds the pair any earlier)
            self._notify(self.tl.now(), r.dst, r, "delivery_known")
        else:
            self._finish(r, "SUCCESS")

    def _active_between(self, a, b):
        for r in self.requests.values():
            if not r.done and r.stats.get("approved") and {r.src, r.dst} == {a, b} \
                    and r.t_start <= self.tl.now() <= r.t_end:
                return r
        return None

    def _reserved_between(self, node, info, a, b):
        """Concurrent traffic: the request whose reservation holds this memory now (several requests may join
        the same end nodes at once, which ``_active_between`` cannot tell apart)."""
        now = self.tl.now()
        for res in node.network_manager.get_timecards()[info.index].reservations:
            if res.start_time <= now <= res.end_time:
                r = self.requests.get(res.identity)
                if r is not None and not r.done and r.stats.get("approved") and {r.src, r.dst} == {a, b}:
                    return r
        return None

    def results(self) -> list[dict]:
        return [r.stats for r in sorted(self.requests.values(), key=lambda x: x.rid)]


# ---------------------------------------------------------------------------------------------
# One simulation run
# ---------------------------------------------------------------------------------------------
@dataclass
class RunSpec:
    graph: nx.Graph
    hw: HardwareProfile
    pairs: list                      # [(src, dst), ...] in issue order
    seed: int
    policies: dict = field(default_factory=dict)   # {graph node: QBHAPolicy kwargs}
    slot_ps: int = 2 * 10**9         # 2 ms between consecutive requests
    setup_ps: int | None = None      # time between issue and reservation start (RSVP round trip)
    window_ps: int = 10**9           # 1 ms reservation window
    swap_failure_budget: int | None = 2
    fidelity_threshold: float = 0.5
    attack_from_request: int = 0     # policies act only on requests with index >= this (attack epoch)
    reseed_modulo: int | None = None # common random numbers per request (see RequestController.issue)
    prune_unused_links: bool = True  # instantiate only links/classical channels used by the routes
    node_swap_prob: dict = field(default_factory=dict)   # {graph node: swap success prob} overrides
    faults: list = field(default_factory=list)          # [(t_ps, graph node, down: bool)]
    routes: list | None = None       # explicit route per request (None entries: hop-count route)
    benign_faults: list = field(default_factory=list)   # [dict(node, kind, prob, t_on_ps, t_off_ps, seed)]
    # Front B options (module docstring; defaults = original behaviour)
    signalling: str = "omniscient"   # "causal": outcomes reach the source after the fibre delay
    issue_times_ps: list | None = None   # issue instant of each request (concurrent traffic); None = slots
    attack_start_ps: int | None = None   # policies act only in [attack_start_ps, attack_end_ps)
    attack_end_ps: int | None = None     # (attack_start_ps is an alternative to attack_from_request)
    record_events: bool = False      # fill ctrl.event_log (G0 event log, keys EVENT_KEYS)


def run_sequence(spec: RunSpec, trace: bool = False):
    if spec.signalling not in SIGNALLING_MODES:
        raise ValueError(f"signalling must be one of {SIGNALLING_MODES}, got {spec.signalling!r}")
    if spec.issue_times_ps is not None:
        if spec.reseed_modulo is not None:
            raise ValueError("issue_times_ps (concurrent traffic) cannot be combined with reseed_modulo: common "
                             "random numbers reseed every node at each issue, which overlapping requests share")
        if len(spec.issue_times_ps) != len(spec.pairs):
            raise ValueError(f"issue_times_ps has {len(spec.issue_times_ps)} instants for {len(spec.pairs)} pairs")
        if any(t < 0 for t in spec.issue_times_ps):
            raise ValueError("issue_times_ps must be non-negative")
    if spec.attack_start_ps is not None and spec.attack_from_request > 0:
        raise ValueError("attack_start_ps and attack_from_request are alternatives: set one of them")
    if spec.routes is not None and len(spec.routes) != len(spec.pairs):
        raise ValueError(f"routes has {len(spec.routes)} entries for {len(spec.pairs)} pairs")
    use_qra_protocols(spec.hw.generation_model)
    graph = spec.graph
    routing = HopRouting(graph)

    def route_of(i, s_, d_):
        explicit = spec.routes[i] if spec.routes is not None else None
        if explicit is None:
            return routing.route(s_, d_)
        explicit = list(explicit)
        simple = len(set(explicit)) == len(explicit)
        if explicit[0] != s_ or explicit[-1] != d_ or not simple or \
                any(not graph.has_edge(a, b) for a, b in zip(explicit, explicit[1:])):
            raise ValueError(f"request {i}: route {explicit} is not a simple path from {s_} to {d_}")
        return explicit

    used_edges = cc_pairs = None
    if spec.prune_unused_links:
        used_edges, cc_pairs = set(), set()
        for i, (s_, d_) in enumerate(spec.pairs):
            rt = route_of(i, s_, d_)
            if rt is None:
                continue
            used_edges.update(tuple(sorted(e)) for e in zip(rt, rt[1:]))
            cc_pairs.update((a, b) for i, a in enumerate(rt) for b in rt[i + 1:])
    topo = build_topology(graph, spec.hw, spec.seed, used_edges, cc_pairs)
    install_hop_routing(topo, graph, routing)
    tl = topo.get_timeline()
    hop_ps = int(spec.hw.link_length_km * 1e3 / SPEED_OF_LIGHT)
    reqs = []
    t = 10**6
    for i, (s, d) in enumerate(spec.pairs):
        route = route_of(i, s, d)
        hops = len(route) - 1 if route else 0
        # RSVP REQUEST travels the path and APPROVE travels back: 2 * hops * L / c, plus margin
        setup = spec.setup_ps if spec.setup_ps is not None else 3 * hops * hop_ps + 10**6
        t_i = t if spec.issue_times_ps is None else int(spec.issue_times_ps[i])
        reqs.append(Request(i, s, d, t_i, t_i + setup, t_i + setup + spec.window_ps, route))
        t += max(spec.slot_ps, setup + spec.window_ps + 10**6)
    ctrl = RequestController(topo, graph, reqs, spec.swap_failure_budget, fidelity_threshold=spec.fidelity_threshold,
                             signalling=spec.signalling, link_length_km=spec.hw.link_length_km,
                             record_events=spec.record_events, concurrent=spec.issue_times_ps is not None)
    ctrl.reseed_modulo = spec.reseed_modulo
    ctrl.base_seed = spec.seed
    for router in ctrl.routers.values():
        DeliveryApp(router, ctrl)
    explicit = {r.rid: r.route for r in reqs if spec.routes is not None and spec.routes[r.rid] is not None}
    if explicit:
        install_explicit_routes(ctrl, explicit)
    # None when the profile has no noise source (decoherence, gate/readout errors, nv_phenom_v2 options)
    noise = NoiseModel.from_profile(spec.hw)
    configure_generation(tl, spec.hw)   # optical interfaces; rejects options photonic generation lacks
    policies = {node_name(v): QBHAPolicy(node=node_name(v), **kw) for v, kw in spec.policies.items()}
    benign: dict = {}
    for f in spec.benign_faults:
        bf = BenignFault(node=node_name(f["node"]), kind=f["kind"], prob=float(f["prob"]),
                         t_on_ps=int(f["t_on_ps"]), t_off_ps=int(f["t_off_ps"]), seed=int(f.get("seed", 0)))
        benign.setdefault(bf.node, []).append(bf)
    tl.qra_ctx = QraContext(noise, policies, ctrl, benign)
    if spec.attack_from_request > 0 and reqs:
        k = min(spec.attack_from_request, len(reqs) - 1)
        tl.qra_ctx.attack_start_ps = reqs[k].t_issue if spec.attack_from_request < len(reqs) else 10**30
    if spec.attack_start_ps is not None:
        tl.qra_ctx.attack_start_ps = int(spec.attack_start_ps)
    if spec.attack_end_ps is not None:
        tl.qra_ctx.attack_end_ps = int(spec.attack_end_ps)
    # stop right after the last request: background processes (e.g. dark counts) never end on their own;
    # causal signalling: until the last news and teardown orders have arrived
    tl.stop_time = max((r.t_end for r in reqs), default=0) + 10**9 + ctrl.max_signal_delay_ps()
    for v, p in spec.node_swap_prob.items():
        ctrl.routers[node_name(v)].swapping_success_prob = p
    for t_f, v, down in spec.faults:
        tl.schedule(Event(t_f, Process(ctrl.routers[node_name(v)], "set_down", [down])))
    tl.init()
    tr = None
    if trace:
        from ..quantum.trace import Tracer
        with Tracer() as tr:
            from ..quantum.protocols import QraSwappingA, QraSwappingB
            tr.patch_class(QraSwappingA)
            tr.patch_class(QraSwappingB)
            tl.run()
    else:
        tl.run()
    ctrl.event_log.sort(key=lambda e: e["t_ps"])   # stable; only NO_ROUTE rows are logged ahead of time
    for rid, route in explicit.items():
        path = ctrl.requests[rid].stats.get("path")
        if path is not None and path != "-".join(map(str, route)):
            raise RouteMismatch(f"request {rid}: declared route {route}, reserved path {path}")
    return ctrl, tr


def install_explicit_routes(ctrl: RequestController, routes: dict) -> None:
    """Source routing through the normal reservation interface: a reservation whose identity (request id) has
    an explicit route is forwarded hop by hop along it instead of by the destination's forwarding table. Only
    the forward RSVP REQUEST uses the table (``dst`` set); approvals and rejections trace the recorded path back,
    so nothing else changes."""
    for router in ctrl.routers.values():
        fwd = router.network_manager.protocol_stack[0]
        here = node_index(router.name)
        original = fwd.push

        def push(dst, msg, next_hop=None, _orig=original, _here=here):
            res = getattr(msg, "reservation", None)
            route = routes.get(getattr(res, "identity", None)) if dst else None
            if route is not None and _here in route and route.index(_here) + 1 < len(route):
                return _orig(None, msg, next_hop=node_name(route[route.index(_here) + 1]))
            return _orig(dst, msg, next_hop)

        fwd.push = push
