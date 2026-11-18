"""Classical control channel between the network nodes and the logically centralized controller.

Every control message is one SeQUeNCe event: it leaves its sender at ``t_sent`` and is handed to its receiver's
handler at ``t_arrival`` (a :class:`~sequence.kernel.process.Process` scheduled on the timeline). Nothing is
delivered earlier, so a decision taken at instant t can only use messages whose handler already ran.

Delay of one message from node a to node b (graph nodes; the controller is co-located with ``controller_node``)::

    t_arrival = t_sent + d(a, b) + processing(kind) + jitter

* ``d(a, b)``: fibre propagation over the shortest path, hops x L / c with c = 2e8 m/s
  (:func:`qra.experiments.sequence_net.signal_delay_ps`, the delay of the simulated classical channels) -- derived
  from the simulated topology;
* ``processing``: ``collection_ps`` for telemetry (batching at the collector, configured), ``command_ps`` for
  commands and acknowledgements (configured);
* ``jitter``: exponential with mean ``jitter_ps`` (0 in the main scenario; sensitivity arm), own generator.

``loss`` drops a message (telemetry is lost for good; commands are retransmitted by the controller until
acknowledged), ``duplicate`` delivers a second copy with an independent jitter (receivers deduplicate by
``msg_id``). Both default to 0. Every message, delivered, lost or duplicated, is recorded in :attr:`log`.

Message kinds (docs/sbrc/01_architecture.md, Table "messages"):

=================  ===================  ===============================================================
kind               sender -> receiver   payload
=================  ===================  ===============================================================
REQ_ISSUED         source -> C          rid, src, dst, route_version, requested_route, t_issue, deadline
PATH_CONFIRMED     source -> C          rid, approved, confirmed_path (RSVP record)
OUTCOME            source -> C          rid, outcome, t_known
SWAP_REPORT        repeater -> C        rid, node, success (authored by the repeater: may be false)
MEAS_RESULT        endpoint -> C        pair_id (= rid), measurer, basis, bit, t_measured
ROUTE_RULE         C -> source          rule_id, avoid, scope, version
ROUTE_DIAG         C -> source          diag_id, candidates (a, b), max_requests
RULE_ACK           source -> C          rule_id | diag_id, version, t_installed
=================  ===================  ===============================================================
"""
from __future__ import annotations

from dataclasses import dataclass, field

import networkx as nx
import numpy as np
from sequence.kernel.event import Event
from sequence.kernel.process import Process

from ..experiments.sequence_net import signal_delay_ps

CONTROLLER = "C"
TELEMETRY = ("REQ_ISSUED", "PATH_CONFIRMED", "OUTCOME", "SWAP_REPORT", "MEAS_RESULT")
COMMANDS = ("ROUTE_RULE", "ROUTE_DIAG")
ACKS = ("RULE_ACK",)
KINDS = TELEMETRY + COMMANDS + ACKS
TRUST = {"REQ_ISSUED": "endpoint", "PATH_CONFIRMED": "operational", "OUTCOME": "endpoint",
         "SWAP_REPORT": "possibly_compromised", "MEAS_RESULT": "endpoint", "ROUTE_RULE": "controller",
         "ROUTE_DIAG": "controller", "RULE_ACK": "endpoint"}


@dataclass
class ChannelConfig:
    collection_ps: int = 10**10        # 10 ms telemetry collection delay (as the benchmark's G1/G3 views)
    command_ps: int = 10**9            # 1 ms command / acknowledgement processing
    jitter_ps: int = 0                 # mean of the exponential jitter (sensitivity)
    loss: float = 0.0                  # drop probability per message (sensitivity)
    duplicate: float = 0.0             # duplication probability per message (sensitivity)
    retransmit_ps: int = 5 * 10**10    # command retransmission timeout (50 ms) when not acknowledged
    seed: int = 0

    def __post_init__(self):
        if not (0.0 <= self.loss < 1.0 and 0.0 <= self.duplicate <= 1.0):
            raise ValueError("loss must be in [0, 1) and duplicate in [0, 1]")
        if min(self.collection_ps, self.command_ps, self.jitter_ps, self.retransmit_ps) < 0:
            raise ValueError("delays must be non-negative")


@dataclass
class Message:
    msg_id: int
    kind: str
    sender: object          # graph node or CONTROLLER
    receiver: object        # graph node or CONTROLLER
    t_sent: int
    payload: dict = field(default_factory=dict)


class ControlChannel:
    """Schedules control messages on the SeQUeNCe timeline and logs them."""

    def __init__(self, timeline, graph: nx.Graph, controller_node, link_length_km: float,
                 config: ChannelConfig | None = None):
        self.tl = timeline
        self.graph = graph
        self.controller_node = controller_node
        self.link_length_km = float(link_length_km)
        self.cfg = config or ChannelConfig()
        self.rng = np.random.default_rng(self.cfg.seed)
        self._hops: dict = {}
        self._next_id = 0
        self._handlers: dict = {}
        self.log: list[dict] = []

    # -- delays ---------------------------------------------------------------------------------
    def _node(self, x):
        return self.controller_node if x == CONTROLLER else x

    def propagation_ps(self, a, b) -> int:
        a, b = self._node(a), self._node(b)
        if a not in self._hops:
            self._hops[a] = nx.single_source_shortest_path_length(self.graph, a)
        return signal_delay_ps(self._hops[a][b], self.link_length_km)

    def processing_ps(self, kind: str) -> int:
        return self.cfg.collection_ps if kind in TELEMETRY else self.cfg.command_ps

    def nominal_delay_ps(self, kind: str, a, b) -> int:
        """Delay without jitter (main scenario)."""
        return self.propagation_ps(a, b) + self.processing_ps(kind)

    # -- sending ----------------------------------------------------------------------------------
    def register(self, receiver, handler) -> None:
        """``handler(msg)`` is called when a message for ``receiver`` arrives."""
        self._handlers[receiver] = handler

    def send(self, kind: str, sender, receiver, payload: dict, t_sent: int | None = None) -> Message:
        if kind not in KINDS:
            raise ValueError(f"unknown message kind {kind!r}")
        t0 = int(self.tl.now() if t_sent is None else t_sent)
        msg = Message(self._next_id, kind, sender, receiver, t0, dict(payload))
        self._next_id += 1
        copies = 1 + int(self.cfg.duplicate > 0 and self.rng.random() < self.cfg.duplicate)
        lost = self.cfg.loss > 0 and self.rng.random() < self.cfg.loss
        for c in range(copies):
            jitter = int(round(self.rng.exponential(self.cfg.jitter_ps))) if self.cfg.jitter_ps > 0 else 0
            t_arr = t0 + self.nominal_delay_ps(kind, sender, receiver) + jitter
            self.log.append(dict(msg_id=msg.msg_id, copy=c, kind=kind, sender=str(sender), receiver=str(receiver),
                                 t_sent=t0, t_arrival=None if lost else int(t_arr), lost=bool(lost),
                                 trust=TRUST[kind], payload=_compact(payload)))
            if lost:
                break
            self.tl.schedule(Event(int(t_arr), Process(self, "_deliver", [msg])))
        return msg

    def _deliver(self, msg: Message) -> None:
        self._handlers[msg.receiver](msg)


def _compact(payload: dict) -> str:
    """Short, deterministic text form of a payload for the message log."""
    parts = []
    for k in sorted(payload):
        v = payload[k]
        if isinstance(v, (list, tuple)):
            v = "-".join(map(str, v))
        parts.append(f"{k}={v}")
    return ";".join(parts)
