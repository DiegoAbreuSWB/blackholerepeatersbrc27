"""Quantum Black Hole Attack (QBHA) policies for malicious repeaters.

A policy is installed on a compromised router. It is consulted by ``QraSwappingA.start`` each time
that router is about to perform an entanglement swap, and returns the action to take:

* ``None``         honest behaviour;
* ``"abort"``      QBHA-abort: skip the BSM and report failure (memories are still released);
* ``"operation"``  QBHA-operation: measure in the wrong basis (Z⊗Z) instead of the Bell basis,
                   then report failure (default) or success (``report="success"``);
* ``"control"``    QBHA-control: perform a correct BSM but drop / delay / corrupt the classical
                   SWAP_RES messages that the end nodes need to finish the protocol.

The policy never touches request bookkeeping, success flags or metrics: any effect on success
rates must emerge from the protocol execution itself. Attack decisions use a dedicated random
stream so that they do not shift the nodes' physical random streams.

Eligibility (what the attacker can observe): the swap belongs to a reservation whose initiator
(or responder, or either, per ``target_role``) is in the attacker's target set. Non-targeted mode
makes every swap eligible.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass
class QBHAPolicy:
    node: str
    variant: str                       # abort | operation | control
    targets: frozenset = frozenset()
    targeted: bool = True
    target_role: str = "initiator"
    intensity: float = 1.0
    report_success: bool = False       # operation variant
    control_mode: str = "drop"         # control variant
    control_delay_ps: int = 0
    seed: int = 0
    log: list = field(default_factory=list)

    def __post_init__(self):
        assert self.variant in ("abort", "operation", "control")
        assert 0.0 <= self.intensity <= 1.0
        self.rng = np.random.default_rng(self.seed)

    def eligible(self, proto) -> bool:
        if not self.targeted:
            return True
        res = getattr(getattr(proto, "rule", None), "reservation", None)
        if res is None:
            return False
        ends = {"initiator": {res.initiator}, "responder": {res.responder},
                "either": {res.initiator, res.responder}}[self.target_role]
        return bool(ends & self.targets)

    def decide(self, proto):
        el = self.eligible(proto)
        act = el and (self.intensity >= 1.0 or self.rng.random() < self.intensity)
        proto.qbha_eligible = el
        res = getattr(getattr(proto, "rule", None), "reservation", None)
        self.log.append(dict(attacker_id=self.node, t_ps=proto.owner.timeline.now(),
                             request_id=getattr(res, "identity", None),
                             initiator=getattr(res, "initiator", None),
                             responder=getattr(res, "responder", None),
                             eligible=el, decided=act, variant=self.variant))
        return self.variant if act else None


def select_attackers(graph, fraction: float, rng: np.random.Generator, placement: str = "random",
                     exclude=()) -> list:
    """floor(fraction * n) attackers, as in the original code (``int(n * BHA_PROP)``)."""
    import networkx as nx
    nodes = [v for v in graph.nodes if v not in set(exclude)]
    k = int(len(graph) * fraction)
    if k <= 0:
        return []
    if placement == "random":
        return list(rng.choice(nodes, size=k, replace=False))
    if placement == "degree":
        score = dict(graph.degree())
    elif placement == "betweenness":
        score = nx.betweenness_centrality(graph)
    else:
        raise ValueError(placement)
    # rank by score, random tie-break
    jitter = {v: rng.random() for v in nodes}
    return sorted(nodes, key=lambda v: (-score[v], jitter[v]))[:k]


def select_targets(graph, attackers, rng: np.random.Generator) -> dict:
    """Each attacker draws one target uniformly among non-malicious nodes (original model)."""
    honest = [v for v in graph.nodes if v not in set(attackers)]
    return {a: honest[int(rng.integers(len(honest)))] for a in attackers} if honest else {}
