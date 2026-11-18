"""Control plane wired into SeQUeNCe: :func:`run_controlled` is the closed-loop counterpart of
:func:`qra.experiments.sequence_net.run_sequence` (which is left untouched).

What changes with respect to ``run_sequence`` (everything else is the same code path):

* every link and classical channel of the graph is instantiated (a rule may reroute a request onto any link);
* the route of a request is decided **at its source when it is issued**, from the rules the source has installed by
  then (:meth:`ControlPlane.route_for`): the default hop-count route, the shortest route avoiding every avoided node
  (if any), or a diagnostic route; the reservation timing (setup, window) follows the chosen route. The RSVP
  request is source-routed along it through the normal reservation interface and the reserved path is checked
  against it after the run (``RouteMismatch``);
* the request controller emits telemetry (:mod:`.channel`) at issue, RSVP result, outcome known at the source,
  each swap (authored by the repeater) and each verification measurement; commands from the controller are
  installed at the sources after ``install_ps`` and acknowledged;
* decisions are SeQUeNCe events every ``step_ps`` (:mod:`.policy`).

With no rule ever installed (``monitor`` mode) the simulated network is exactly the one of ``run_sequence`` for the
same ``RunSpec``: observing does not change the physics (``tests/test_control_plane.py``). Verification pairs are
sampled from the delivered state without changing the simulator's state; their consumption is accounted for in
the request records (``verify_consumed``), so they are never counted as pairs available to the application.

Attacker-side telemetry behaviour (``report_policy``): ``honest`` (a compromised repeater reports what it announced
on the protocol: abort -> failure, operation_success -> success) or ``suppress`` (it omits the reports of the swaps
it sabotaged). Ground truth (``attackers``) is used only to simulate the attacker, never by the controller.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import networkx as nx
import numpy as np
from sequence.constants import SPEED_OF_LIGHT
from sequence.kernel.event import Event
from sequence.kernel.process import Process

from ..attacks.qbha import QBHAPolicy
from ..experiments.sequence_net import (BenignFault, DeliveryApp, QraContext, Request, RequestController,
                                        RouteMismatch, RunSpec, build_topology, install_explicit_routes,
                                        install_hop_routing, node_index, node_name)
from ..physical.noise import NoiseModel
from ..quantum.probe import pair_density
from ..quantum.protocols import configure_generation, use_qra_protocols
from ..routing.hops import HopRouting
from .channel import CONTROLLER, ChannelConfig, ControlChannel
from .detector import EvidenceStore
from .policy import Policy, PolicyConfig
from .verify import VerificationPlan, sample_bits

REPORT_POLICIES = ("honest", "suppress")


@dataclass
class ControlConfig:
    policy: PolicyConfig = field(default_factory=PolicyConfig)
    channel: ChannelConfig = field(default_factory=ChannelConfig)
    budget: float = 0.2                 # fraction of requests designated as verification pairs
    verify_seed: int = 0
    controller: object = "center"       # graph node hosting the controller, or "center"
    install_ps: int = 10**9             # 1 ms to install a command at a source (configured)
    report_policy: str = "honest"
    attackers: tuple = ()               # nodes running a QBHA policy (attacker-side telemetry behaviour only)
    oracle: dict | None = None          # {"node": v, "scope": s | "all", "t_ps": t}: rule installed with no delay

    def __post_init__(self):
        if self.report_policy not in REPORT_POLICIES:
            raise ValueError(f"report_policy must be one of {REPORT_POLICIES}")
        if self.policy.mode == "oracle" and not self.oracle:
            raise ValueError("oracle mode needs ControlConfig.oracle")


def controller_node(graph, choice="center"):
    """The lowest-labelled node of minimum eccentricity (the benchmark's G1 controller placement)."""
    if choice == "center":
        return min(nx.center(graph))
    return choice


@dataclass
class SourceState:
    rules: list = field(default_factory=list)      # dicts(rule_id, avoid, scope)
    version: int = 0
    diag: dict | None = None
    seen: set = field(default_factory=set)         # command ids already installed (idempotence)


class ControlPlane:
    def __init__(self, ctrl: "ControlledRequestController", graph: nx.Graph, cfg: ControlConfig,
                 link_length_km: float, n_requests: int):
        self.ctrl = ctrl
        self.tl = ctrl.tl
        self.graph = graph
        self.cfg = cfg
        self.c_node = controller_node(graph, cfg.controller)
        self.channel = ControlChannel(self.tl, graph, self.c_node, link_length_km, cfg.channel)
        self.store = EvidenceStore(graph)
        self.policy = Policy(cfg.policy, self.store, graph, self._command)
        self.plan = VerificationPlan.draw(n_requests, cfg.budget, cfg.verify_seed)
        self.routing = HopRouting(graph)
        self._avoid_routing: dict = {}
        self.src = {v: SourceState() for v in graph.nodes}
        self.received: list[dict] = []
        self.meta: dict = {}
        self.rules: dict = {}
        self.diags: dict = {}
        self.suppressed: list[dict] = []
        self.would_send: list[dict] = []
        self.attackers = set(cfg.attackers)
        self.channel.register(CONTROLLER, self._at_controller)
        for v in graph.nodes:
            self.channel.register(v, lambda msg, _v=v: self._at_node(_v, msg))

    # -- scheduling ---------------------------------------------------------------------------------
    def schedule(self, stop_time: int) -> None:
        step = int(self.cfg.policy.step_ps)
        for k in range(1, int(stop_time // step) + 1):
            self.tl.schedule(Event(k * step, Process(self, "_decide", [])))
        o = self.cfg.oracle
        if self.cfg.policy.mode == "oracle":
            sources = sorted(v for v in self.graph.nodes if v != o["node"]) if o["scope"] == "all" else [o["scope"]]
            self.rules[0] = dict(rule_id=0, node=o["node"], scope=o["scope"], stream="oracle", t_cmd=int(o["t_ps"]),
                                 installed={}, acks={}, t_verified=None, oracle=True)
            for s in sources:
                self.tl.schedule(Event(int(o["t_ps"]), Process(self, "_install", [s, "ROUTE_RULE",
                                 dict(rule_id=0, avoid=o["node"], scope=o["scope"]), False])))

    def _decide(self) -> None:
        self.policy.step(int(self.tl.now()))

    # -- routes at the source ------------------------------------------------------------------------
    def _route_avoiding(self, s, d, avoid: frozenset):
        if avoid not in self._avoid_routing:
            self._avoid_routing[avoid] = HopRouting(self.graph.subgraph([v for v in self.graph.nodes
                                                                          if v not in avoid]))
        sub = self._avoid_routing[avoid]
        if s not in sub.graph or d not in sub.graph:
            return None
        return sub.route(s, d)

    def route_for(self, r: Request) -> tuple[list, dict]:
        s, d = r.src, r.dst
        st = self.src[s]
        default = self.routing.route(s, d)
        avoid = frozenset(x["avoid"] for x in st.rules if x["scope"] in ("all", s)) - {s, d}
        meta = dict(default_route=default, route_version=st.version, avoid=",".join(map(str, sorted(avoid))),
                    rerouted=False, no_alternative=False, diag=False)
        route = default
        if avoid and set(default[1:-1]) & avoid:
            alt = self._route_avoiding(s, d, avoid)
            if alt is None:
                meta["no_alternative"] = True
            else:
                route = alt
                meta["rerouted"] = True
        dg = st.diag
        now = self.tl.now()
        if dg is not None and dg["remaining"] > 0 and now < dg["until_ps"] and d in dg["routes"]:
            opts = dg["routes"][d]
            cand = opts[dg["counter"] % len(opts)]
            if not (set(cand[1:-1]) & avoid):
                route = list(cand)
                dg["counter"] += 1
                dg["remaining"] -= 1
                meta.update(diag=True, rerouted=route != default)
        return list(route), meta

    # -- telemetry ------------------------------------------------------------------------------------
    def _tele(self, kind, sender, payload):
        self.channel.send(kind, sender, CONTROLLER, payload)

    def on_issue(self, r: Request, meta: dict) -> None:
        rid = r.rid
        des = self.plan.is_designated(rid)
        self.meta[rid] = dict(meta, designated=des, basis=self.plan.basis_of(rid) if des else None,
                              m_src=None, m_dst=None, verify_consumed=False)
        self._tele("REQ_ISSUED", r.src, dict(rid=rid, src=r.src, dst=r.dst, route_version=meta["route_version"],
                                             requested_route=list(r.route), t_issue=int(r.t_issue),
                                             deadline=int(r.t_end)))

    def on_reservation(self, r: Request, approved: bool, path) -> None:
        self._tele("PATH_CONFIRMED", r.src, dict(rid=r.rid, approved=bool(approved),
                                                 confirmed_path=list(path) if path else None))

    def on_outcome(self, r: Request, outcome: str) -> None:
        self._tele("OUTCOME", r.src, dict(rid=r.rid, outcome=outcome, t_known=int(self.tl.now())))

    def on_swap(self, proto, r: Request) -> None:
        node = node_index(proto.owner.name)
        if self.cfg.report_policy == "suppress" and node in self.attackers and proto.qbha_triggered:
            self.suppressed.append(dict(t_ps=int(self.tl.now()), node=node, rid=r.rid))
            return
        self._tele("SWAP_REPORT", node, dict(rid=r.rid, node=node, success=bool(proto.is_success)))

    def on_delivery(self, r: Request, rho: np.ndarray) -> None:
        m = self.meta.get(r.rid)
        if m is None or not m["designated"]:
            return
        basis = m["basis"]
        b_src, b_dst = sample_bits(rho, basis, float(self.plan.u_meas[r.rid]))
        m.update(m_src=b_src, m_dst=b_dst, verify_consumed=True, t_measured=int(self.tl.now()))
        t = int(self.tl.now())
        self._tele("MEAS_RESULT", r.src, dict(rid=r.rid, measurer=r.src, basis=basis, bit=b_src, t_measured=t))
        self._tele("MEAS_RESULT", r.dst, dict(rid=r.rid, measurer=r.dst, basis=basis, bit=b_dst, t_measured=t))

    # -- controller side ----------------------------------------------------------------------------
    def _at_controller(self, msg) -> None:
        now = int(self.tl.now())
        self.received.append(dict(seq=len(self.received), msg_id=msg.msg_id, kind=msg.kind, sender=msg.sender,
                                  payload=msg.payload, t_sent=msg.t_sent, t_arrival=now))
        self.store.ingest(msg.kind, msg.payload, now, msg.msg_id)
        p = msg.payload
        if msg.kind == "RULE_ACK" and "diag_id" in p and p["diag_id"] in self.diags:
            self.diags[p["diag_id"]].setdefault("acks", {}).setdefault(msg.sender, now)
        if msg.kind == "RULE_ACK" and "rule_id" in p and p["rule_id"] in self.rules:
            rule = self.rules[p["rule_id"]]
            rule["acks"].setdefault(msg.sender, now)
            rule.setdefault("ack_versions", {}).setdefault(msg.sender, int(p["version"]))
        elif msg.kind == "PATH_CONFIRMED" and p.get("approved") and p.get("confirmed_path"):
            self._check_verified(p["rid"], tuple(p["confirmed_path"]), now)

    def _check_verified(self, rid, path, now) -> None:
        rq = self.store.requests.get(rid)
        if rq is None or rq.get("src") is None:
            return
        for rule in self.rules.values():
            if rule["t_verified"] is not None:
                continue
            s = rq["src"]
            ver = rule.get("ack_versions", {}).get(s)     # known to the controller from the source's RULE_ACK
            if ver is None or (rule["scope"] not in ("all", s)) or rq.get("version") is None or rq["version"] < ver:
                continue
            if rule["node"] not in path[1:-1] and rule["node"] in (self.routing.route(s, rq["dst"]) or [])[1:-1]:
                rule["t_verified"] = now
                rule["verified_rid"] = rid

    def _command(self, kind: str, receiver, payload: dict) -> None:
        now = int(self.tl.now())
        if kind == "ROUTE_RULE":
            rid = payload["rule_id"]
            self.rules.setdefault(rid, dict(rule_id=rid, node=payload["avoid"], scope=payload["scope"],
                                            stream=self.policy.actions[-1].get("stream"), t_cmd=now, installed={},
                                            acks={}, versions={}, t_verified=None, oracle=False))
        elif kind == "ROUTE_DIAG":
            self.diags.setdefault(payload["diag_id"], dict(diag_id=payload["diag_id"], source=receiver,
                                                           a=payload["a"], b=payload["b"], t_cmd=now, installed=None,
                                                           n_requests=0))
        if self.cfg.policy.mode != "respond":
            self.would_send.append(dict(t_ps=now, kind=kind, receiver=receiver, **{k: v for k, v in payload.items()
                                                                                   if k != "routes"}))
            return
        self.channel.send(kind, CONTROLLER, receiver, payload)
        if self.cfg.channel.loss > 0:
            self.tl.schedule(Event(now + self.cfg.channel.retransmit_ps,
                                   Process(self, "_retransmit", [kind, receiver, payload])))

    def _retransmit(self, kind, receiver, payload) -> None:
        key = payload.get("rule_id", payload.get("diag_id"))
        table = self.rules if kind == "ROUTE_RULE" else self.diags
        acked = receiver in table.get(key, {}).get("acks", {})       # known to the controller only by RULE_ACK
        if not acked:
            self.channel.send(kind, CONTROLLER, receiver, payload)
            self.tl.schedule(Event(int(self.tl.now()) + self.cfg.channel.retransmit_ps,
                                   Process(self, "_retransmit", [kind, receiver, payload])))

    # -- node side ------------------------------------------------------------------------------------
    def _at_node(self, v, msg) -> None:
        if msg.kind in ("ROUTE_RULE", "ROUTE_DIAG"):
            self.tl.schedule(Event(int(self.tl.now()) + self.cfg.install_ps,
                                   Process(self, "_install", [v, msg.kind, msg.payload, True])))

    def _install(self, v, kind, payload, ack: bool) -> None:
        st = self.src[v]
        key = (kind, payload.get("rule_id", payload.get("diag_id")))
        now = int(self.tl.now())
        if key in st.seen:            # duplicate or retransmitted command: idempotent, acknowledged again
            if ack:
                k = "rule_id" if kind == "ROUTE_RULE" else "diag_id"
                self.channel.send("RULE_ACK", v, CONTROLLER, {k: key[1], "version": st.version, "t_installed": now,
                                                               "repeat": True})
            return
        st.seen.add(key)
        if kind == "ROUTE_RULE":
            st.rules.append(dict(rule_id=payload["rule_id"], avoid=payload["avoid"], scope=payload["scope"]))
            st.version += 1
            if st.diag is not None:
                st.diag = None                       # a rule ends any diagnosis at this source
            rule = self.rules[payload["rule_id"]]
            rule["installed"][v] = now
            rule.setdefault("versions", {})[v] = st.version
            if ack:
                self.channel.send("RULE_ACK", v, CONTROLLER, dict(rule_id=payload["rule_id"], version=st.version,
                                                                   t_installed=now))
        else:
            st.diag = dict(diag_id=payload["diag_id"], a=payload["a"], b=payload["b"], routes=payload["routes"],
                           remaining=int(payload["max_requests"]), until_ps=int(payload["until_ps"]), counter=0)
            self.diags[payload["diag_id"]]["installed"] = now
            if ack:
                self.channel.send("RULE_ACK", v, CONTROLLER, dict(diag_id=payload["diag_id"], version=st.version,
                                                                   t_installed=now))


# -------------------------------------------------------------------------------------------------
# Request controller with the control plane
# -------------------------------------------------------------------------------------------------
class ControlledRequestController(RequestController):
    """``RequestController`` whose requests are routed at issue time by the control plane and which emits telemetry.
    The legacy class is not modified; with no rule installed the hooks only observe."""

    plane: ControlPlane | None = None

    def __init__(self, *args, hop_ps: int, setup_ps: int | None, window_ps: int, **kw):
        super().__init__(*args, **kw)
        self.hop_ps = int(hop_ps)
        self.setup_fixed = setup_ps
        self.window_ps = int(window_ps)
        self.dyn_routes: dict = {}

    def issue(self, rid):
        r = self.requests[rid]
        route, meta = self.plane.route_for(r)
        hops = len(route) - 1
        setup = self.setup_fixed if self.setup_fixed is not None else 3 * hops * self.hop_ps + 10**6
        planned_end = r.t_end
        r.route = route
        r.t_start = r.t_issue + setup
        r.t_end = r.t_start + self.window_ps
        r.stats.update(route="-".join(map(str, route)), hops=hops, t_start=r.t_start, t_end=r.t_end)
        if r.t_end != planned_end:      # the close event scheduled at construction ignores an early firing
            self.tl.schedule(Event(r.t_end + 1, Process(self, "close", [rid])))
        self.dyn_routes[rid] = route
        self.plane.on_issue(r, meta)
        super().issue(rid)

    def close(self, rid):
        r = self.requests[rid]
        if self.tl.now() <= r.t_end:     # planned close of a request whose chosen route is longer
            return
        super().close(rid)

    def on_reservation(self, reservation, result):
        super().on_reservation(reservation, result)
        r = self.requests.get(reservation.identity)
        if r is not None and self.plane is not None:
            path = [node_index(p) for p in reservation.path] if result and reservation.path else None
            self.plane.on_reservation(r, bool(result), path)

    def _finish(self, r, outcome):
        was = r.done
        super()._finish(r, outcome)
        if not was and r.done and self.plane is not None and r.route is not None:
            self.plane.on_outcome(r, outcome)

    def on_swap(self, proto, decision):
        super().on_swap(proto, decision)
        r = self._req(proto)
        if r is not None and self.plane is not None:
            self.plane.on_swap(proto, r)

    def on_memory(self, node, info):
        r = None
        if info.state in ("ENTANGLED", "PURIFIED") and info.remote_node is not None:
            a, b = int(node.name[1:]), int(info.remote_node[1:])
            r = self._reserved_between(node, info, a, b) if self.concurrent else self._active_between(a, b)
        before = r.stats["delivered"] if r is not None else None
        super().on_memory(node, info)
        if r is not None and not before and r.stats["delivered"] and self.plane is not None:
            remote_mem = self.tl.get_entity_by_name(info.remote_memo)
            a = int(node.name[1:])
            m_src, m_dst = (info.memory, remote_mem) if a == r.src else (remote_mem, info.memory)
            self.plane.on_delivery(r, pair_density(self.tl, m_src, m_dst))


def run_controlled(spec: RunSpec, control: ControlConfig):
    """Closed-loop run of ``spec`` (module docstring). Returns (request controller, control plane)."""
    if spec.reseed_modulo is not None:
        raise ValueError("closed-loop runs do not support reseed_modulo")
    if spec.issue_times_ps is not None and len(spec.issue_times_ps) != len(spec.pairs):
        raise ValueError("issue_times_ps and pairs differ in length")
    if spec.routes is not None:
        raise ValueError("closed-loop runs route at the source (RunSpec.routes must be None)")
    use_qra_protocols(spec.hw.generation_model)
    graph = spec.graph
    routing = HopRouting(graph)
    topo = build_topology(graph, spec.hw, spec.seed, used_edges=None, cc_pairs=None)
    install_hop_routing(topo, graph, routing)
    tl = topo.get_timeline()
    hop_ps = int(spec.hw.link_length_km * 1e3 / SPEED_OF_LIGHT)
    reqs, t = [], 10**6
    for i, (s, d) in enumerate(spec.pairs):
        route = routing.route(s, d)
        hops = len(route) - 1 if route else 0
        setup = spec.setup_ps if spec.setup_ps is not None else 3 * hops * hop_ps + 10**6
        t_i = t if spec.issue_times_ps is None else int(spec.issue_times_ps[i])
        reqs.append(Request(i, s, d, t_i, t_i + setup, t_i + setup + spec.window_ps, route))
        t += max(spec.slot_ps, setup + spec.window_ps + 10**6)
    ctrl = ControlledRequestController(topo, graph, reqs, spec.swap_failure_budget,
                                       fidelity_threshold=spec.fidelity_threshold, signalling=spec.signalling,
                                       link_length_km=spec.hw.link_length_km, record_events=spec.record_events,
                                       concurrent=spec.issue_times_ps is not None, hop_ps=hop_ps,
                                       setup_ps=spec.setup_ps, window_ps=spec.window_ps)
    ctrl.base_seed = spec.seed
    for router in ctrl.routers.values():
        DeliveryApp(router, ctrl)
    install_explicit_routes(ctrl, ctrl.dyn_routes)
    noise = NoiseModel.from_profile(spec.hw)
    configure_generation(tl, spec.hw)
    policies = {node_name(v): QBHAPolicy(node=node_name(v), **kw) for v, kw in spec.policies.items()}
    benign: dict = {}
    for f in spec.benign_faults:
        bf = BenignFault(node=node_name(f["node"]), kind=f["kind"], prob=float(f["prob"]),
                         t_on_ps=int(f["t_on_ps"]), t_off_ps=int(f["t_off_ps"]), seed=int(f.get("seed", 0)))
        benign.setdefault(bf.node, []).append(bf)
    tl.qra_ctx = QraContext(noise, policies, ctrl, benign)
    if spec.attack_from_request > 0:
        raise ValueError("closed-loop runs use attack_start_ps / attack_end_ps")
    if spec.attack_start_ps is not None:
        tl.qra_ctx.attack_start_ps = int(spec.attack_start_ps)
    if spec.attack_end_ps is not None:
        tl.qra_ctx.attack_end_ps = int(spec.attack_end_ps)
    plane = ControlPlane(ctrl, graph, control, spec.hw.link_length_km, len(reqs))
    ctrl.plane = plane
    # longest causal news: twice the graph diameter in fibre delay, plus the control-plane delays
    diam = nx.diameter(graph) if nx.is_connected(graph) else len(graph)
    extra = 2 * diam * hop_ps + control.channel.collection_ps
    tl.stop_time = max((r.t_end for r in reqs), default=0) + 10**9 + extra + 10**9
    plane.schedule(tl.stop_time)
    for v, p in spec.node_swap_prob.items():
        ctrl.routers[node_name(v)].swapping_success_prob = p
    for t_f, v, down in spec.faults:
        tl.schedule(Event(t_f, Process(ctrl.routers[node_name(v)], "set_down", [down])))
    tl.init()
    tl.run()
    ctrl.event_log.sort(key=lambda e: e["t_ps"])
    for rid, route in ctrl.dyn_routes.items():
        path = ctrl.requests[rid].stats.get("path")
        if path is not None and path != "-".join(map(str, route)):
            raise RouteMismatch(f"request {rid}: requested route {route}, reserved path {path}")
    return ctrl, plane
