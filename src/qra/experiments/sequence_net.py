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
from ..physical.noise import NoiseModel
from ..physical.params import HardwareProfile
from ..quantum.bell import summarize
from ..quantum.probe import pair_density
from ..quantum.protocols import reservation_of, use_qra_protocols
from ..routing.hops import HopRouting

PS = 10**12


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
        d = hops[a][b] * L_m
        cconn.append({"node1": node_name(a), "node2": node_name(b),
                      "delay": max(1, int(round(d / SPEED_OF_LIGHT)))})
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
    done: bool = False


class QraContext:
    """Attached to the timeline as ``tl.qra_ctx``; receives protocol hooks."""

    def __init__(self, noise: NoiseModel | None, policies: dict[str, QBHAPolicy], controller):
        self.noise = noise
        self.policies = policies
        self.controller = controller

    attack_start_ps: int = 0

    def attack_policy(self, node_name_: str):
        if self.controller.tl.now() < self.attack_start_ps:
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
                 fidelity_threshold: float = 0.5):
        self.topo = topo
        self.tl = topo.get_timeline()
        self.graph = graph
        self.requests = {r.rid: r for r in requests}
        self.budget = swap_failure_budget
        self.target_label_fidelity = target_label_fidelity
        self.fidelity_threshold = fidelity_threshold
        self.routers = {r.name: r for r in topo.get_nodes_by_type(RouterNetTopo.QUANTUM_ROUTER)}
        self.all_nodes = sorted(list(self.routers.values()) + list(topo.get_nodes_by_type(RouterNetTopo.BSM_NODE)),
                                key=lambda nd: nd.name)
        self.reseed_modulo = None
        self.base_seed = 0
        self.swap_log: list[dict] = []
        for r in requests:
            r.stats = dict(rid=r.rid, src=r.src, dst=r.dst,
                           route=None if r.route is None else "-".join(map(str, r.route)),
                           hops=None if r.route is None else len(r.route) - 1,
                           approved=None, outcome=None, t_issue=r.t_issue, t_start=r.t_start,
                           t_end=r.t_end, t_done=None, latency_ps=None, path=None,
                           eg_success=0, eg_fail=0, swaps=0, swaps_ok=0, n_fail_natural=0,
                           n_fail_malicious=0, triggered=0, eligible_swaps=0, esb_accept=0,
                           esb_reject=0, delivered=0)
            if r.route is None:
                r.stats["outcome"] = "NO_ROUTE"
                r.done = True
                continue
            self.tl.schedule(Event(r.t_issue, Process(self, "issue", [r.rid])))
            self.tl.schedule(Event(r.t_end + 1, Process(self, "close", [r.rid])))

    # -- lifecycle --------------------------------------------------------------------------
    def issue(self, rid):
        r = self.requests[rid]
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
        if result:
            r.stats["path"] = "-".join(p[1:] for p in reservation.path) if reservation.path else None
        else:
            self._finish(r, "REJECTED")

    def close(self, rid):
        r = self.requests[rid]
        if not r.done:
            self._finish(r, "TIMEOUT" if r.stats["approved"] else "REJECTED")

    def _finish(self, r: Request, outcome: str):
        if r.done:
            return
        r.done = True
        r.stats["outcome"] = outcome
        r.stats["t_done"] = self.tl.now()
        used = r.stats["hops"] if r.stats["delivered"] else 0
        r.stats["pairs_wasted"] = r.stats["eg_success"] - used
        if r.reservation is not None and r.stats["approved"]:
            self.tl.schedule(Event(self.tl.now(), Process(self, "teardown", [r.rid])))

    def teardown(self, rid):
        r = self.requests[rid]
        for nm in (r.reservation.path or []):
            self.routers[nm].resource_manager.expire_rules_by_reservation(r.reservation)

    def _req(self, proto):
        res = reservation_of(proto)
        return self.requests.get(getattr(res, "identity", None)) if res is not None else None

    # -- protocol observations ---------------------------------------------------------------
    def on_generation(self, proto, success):
        r = self._req(proto)
        if r is not None and not r.done:
            # each heralded pair is reported by both ends; count it once (primary side)
            if success and proto.primary:
                r.stats["eg_success"] += 1
            elif not success and proto.primary:
                r.stats["eg_fail"] += 1

    def on_generation_attempts(self, proto, n_fail):
        r = self._req(proto)
        if r is not None and not r.done:
            r.stats["eg_fail"] += n_fail

    def on_swap(self, proto, decision):
        r = self._req(proto)
        rec = dict(t_ps=self.tl.now(), node=proto.owner.name, request_id=getattr(r, "rid", None),
                   natural_success=proto.natural_success, reported_success=proto.is_success,
                   eligible=getattr(proto, "qbha_eligible", False), triggered=proto.qbha_triggered,
                   stage=proto.qbha_stage, decision=decision)
        self.swap_log.append(rec)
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
            self._finish(r, "FAIL_SWAP")

    def on_swap_b(self, proto, src, msg):
        r = self._req(proto)
        if r is not None and not r.done:
            ok = msg.fidelity > 0 and proto.memory.entangled_memory["node_id"] is not None
            r.stats["esb_accept" if ok else "esb_reject"] += 1

    def on_memory(self, node, info):
        if info.state not in ("ENTANGLED", "PURIFIED") or info.remote_node is None:
            return
        a, b = int(node.name[1:]), int(info.remote_node[1:])
        r = self._active_between(a, b)
        if r is None:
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
        self._finish(r, "SUCCESS")

    def _active_between(self, a, b):
        for r in self.requests.values():
            if not r.done and r.stats.get("approved") and {r.src, r.dst} == {a, b} \
                    and r.t_start <= self.tl.now() <= r.t_end:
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


def run_sequence(spec: RunSpec, trace: bool = False):
    use_qra_protocols(spec.hw.generation_model)
    graph = spec.graph
    routing = HopRouting(graph)
    used_edges = cc_pairs = None
    if spec.prune_unused_links:
        used_edges, cc_pairs = set(), set()
        for s_, d_ in spec.pairs:
            rt = routing.route(s_, d_)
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
        route = routing.route(s, d)
        hops = len(route) - 1 if route else 0
        # RSVP REQUEST travels the path and APPROVE travels back: 2 * hops * L / c, plus margin
        setup = spec.setup_ps if spec.setup_ps is not None else 3 * hops * hop_ps + 10**6
        reqs.append(Request(i, s, d, t, t + setup, t + setup + spec.window_ps, route))
        t += max(spec.slot_ps, setup + spec.window_ps + 10**6)
    ctrl = RequestController(topo, graph, reqs, spec.swap_failure_budget, fidelity_threshold=spec.fidelity_threshold)
    ctrl.reseed_modulo = spec.reseed_modulo
    ctrl.base_seed = spec.seed
    for router in ctrl.routers.values():
        DeliveryApp(router, ctrl)
    noise = None
    if spec.hw.t_coherence_s > 0 or spec.hw.gate_fidelity < 1 or spec.hw.meas_fidelity < 1:
        noise = NoiseModel(spec.hw.t_coherence_s, spec.hw.decoherence_errors,
                           spec.hw.gate_fidelity, spec.hw.meas_fidelity)
    policies = {node_name(v): QBHAPolicy(node=node_name(v), **kw) for v, kw in spec.policies.items()}
    tl.qra_ctx = QraContext(noise, policies, ctrl)
    if spec.attack_from_request > 0 and reqs:
        k = min(spec.attack_from_request, len(reqs) - 1)
        tl.qra_ctx.attack_start_ps = reqs[k].t_issue if spec.attack_from_request < len(reqs) else 10**30
    # stop right after the last request: background processes (e.g. dark counts) never end on their own
    tl.stop_time = max((r.t_end for r in reqs), default=0) + 10**9
    for v, p in spec.node_swap_prob.items():
        ctrl.routers[node_name(v)].swapping_success_prob = p
    for t_f, v, down in spec.faults:
        tl.schedule(Event(t_f, Process(ctrl.routers[node_name(v)], "set_down", [down])))
    tl.init()
    if trace:
        from ..quantum.trace import Tracer
        with Tracer() as tr:
            from ..quantum.protocols import QraSwappingA, QraSwappingB
            tr.patch_class(QraSwappingA)
            tr.patch_class(QraSwappingB)
            tl.run()
        return ctrl, tr
    tl.run()
    return ctrl, None
