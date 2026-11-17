"""Calibrated fast-forward Barrett-Kok generation (qra extension; used only where photonic BK is
computationally infeasible).

SeQUeNCe's photonic BK (``BarretKokA`` + ``SingleAtomBSM``) costs ~20 events per heralding attempt;
with near-term efficiencies (eta ~ 0.05, ~10^3 attempts per pair) it cannot be run at network scale
in pure Python. This protocol reproduces the *same* attempt statistics and timing without simulating
individual attempts:

Per attempt, with per-photon detection probability eta = eta_mem * eta_fibre(L/2) * eta_det
(derived from SeQUeNCe's SingleAtomBSM logic, including the detector dead-time effect when both
photons hit the same detector):

* success                       p_S  = eta^2 / 2
* failure detected in round 2   p_R2 = eta(1-eta)/2 + (eta^2/2 + 2 eta (1-eta)) / 4
* failure detected in round 1   p_R1 = 1 - p_S - p_R2

Timing (measured on SeQUeNCe's BK with this project's topology builder, classical delay = L/c,
and matching the BK message sequence): counted from the primary node's ``start()``, a success is
heralded at 6 L/c, a round-1 failure is detected at 3 L/c and a round-2 failure at 6 L/c; every retry
then pays the resource-manager re-pairing delay before the next primary ``start()``: delta = L/c if the
primary answered the pairing request, 2 L/c if it sent it (intervals 4/7 L/c and 5/8 L/c respectively,
as observed in traces).
The pair is born at the round-2 click (herald time - L/2c) as the same Werner state with
``raw_fidelity`` that SeQUeNCe writes; decoherence is accounted from the click time.

Differences from photonic BK (documented, validated in tests/test_memory_decoherence.py):
dark counts are neglected (10 Hz x 150 ps window ~ 1.5e-9 per window) and the memory cutoff timer
starts at the click instead of at the start of the last attempt.

nv_phenom_v2 options (docs/ids/07_implementation_contracts.md, Front A; all off by default):

* per-attempt memory noise (a0, b0 of ``NoiseModel``): at a herald on link (u, v) after n attempts in
  [t_ini, t_herald], every other memory already holding a qubit at u or v (birth t_b = its click time)
  receives n_eff = n (t_herald - max(t_b, t_ini)) / (t_herald - t_ini) attempts of noise. Exact when
  generation is sequential (t_b <= t_ini); attempts of a sequence that never heralds (teardown) are not
  charged, which only affects memories that the same teardown discards. n is the number of Barrett-Kok
  attempts (n_fail + 1): an attempt that reaches round 2 involves a second optical excitation but is
  charged as one attempt (contract 07: a0/b0 per attempt); nv_phenom_v2 has ~1.05 excitation rounds per
  attempt (eta = 0.052);
* transfer noise: the heralded qubit at a node that is an intermediate node of the reservation gets a
  single-qubit depolarizing channel with lambda = transfer_fidelity (electron -> 13C transfer);
* ``optical_interfaces_per_node`` = k: a node attempts on at most k links at a time. A link starts when
  one interface is free at each end (t_ini = max(start, free_u, free_v)) and holds both until its herald.
  Each interface keeps every live booking (a link is booked behind the previous ones and stays booked
  until it heralds or is torn down), so it is busy until the last herald among its live bookings. A booking
  removed before its herald (teardown) no longer occupies the interface; a link that was already waiting
  for it keeps its planned start (conservative).

"""
from __future__ import annotations

import numpy as np
from sequence.constants import BARRET_KOK, SPEED_OF_LIGHT
from sequence.entanglement_management.generation.generation_base import EntanglementGenerationA
from sequence.kernel.event import Event
from sequence.kernel.process import Process
from sequence.resource_management.memory_manager import MemoryInfo
from sequence.utils import metrics
from sequence.utils.metrics.event_types import EventTypes

from .bell import werner
from .protocols import ctx_of, is_intermediate

QRA_FAST_BK = "qra_fast_bk"


def bk_attempt_probs(eta: float) -> tuple[float, float, float]:
    p_s = eta * eta / 2
    p_r2 = eta * (1 - eta) / 2 + (eta * eta / 2 + 2 * eta * (1 - eta)) / 4
    return p_s, p_r2, 1 - p_s - p_r2


def link_eta(router, middle: str) -> float:
    qc = router.qchannels[middle]
    mem_eff = router.get_components_by_type("MemoryArray")[0][0].efficiency
    bsm_node = router.timeline.get_entity_by_name(middle)
    bsm = bsm_node.get_components_by_type("SingleAtomBSM")[0]
    det_eff = bsm.detectors[0].efficiency
    return mem_eff * (1 - qc.loss) * det_eff


def sample_bk(rng: np.random.Generator, eta: float, hop_ps: int, requester: bool) -> tuple[int, int, int]:
    """Return (elapsed_ps from the primary's start until herald, n_fail_round1, n_fail_round2)."""
    p_s, p_r2, p_r1 = bk_attempt_probs(eta)
    if p_s <= 0:
        return -1, 0, 0
    n_fail = int(rng.geometric(p_s)) - 1
    n_r2 = int(rng.binomial(n_fail, p_r2 / (p_r1 + p_r2))) if n_fail > 0 else 0
    n_r1 = n_fail - n_r2
    delta = (2 if requester else 1) * hop_ps
    elapsed = n_r1 * (3 * hop_ps + delta) + n_r2 * (6 * hop_ps + delta) + 6 * hop_ps
    return elapsed, n_r1, n_r2


def _interface_slots(node, k: int) -> list[list]:
    """Per-node optical interfaces: k slots, each a list of live bookings [t_herald_ps, holder protocol]."""
    slots = getattr(node, "_qra_interfaces", None)
    if slots is None or len(slots) != k:
        slots = node._qra_interfaces = [[] for _ in range(k)]
    return slots


def _slot_free_at(slot) -> int:
    """Instant the interface becomes free: the last herald among its bookings that can still herald.

    Bookings whose holder was removed (herald done or teardown) are dropped: the interface was released when
    they stopped. Earlier live bookings are kept, so tearing down a link that waits behind an active one does
    not free the interface while the active one is still attempting.
    """
    slot[:] = [b for b in slot if b[1]._qra_pending()]
    return max((t for t, _ in slot), default=0)


def _earliest_slot(node, k: int) -> list:
    return min(_interface_slots(node, k), key=_slot_free_at)


@EntanglementGenerationA.register(QRA_FAST_BK)
class QraFastBarretKokA(EntanglementGenerationA):
    def __init__(self, owner, name, middle, other, memory, **kwargs):
        super().__init__(owner, name, middle, other, memory)
        self.protocol_type = BARRET_KOK
        self.attempts = 0
        self._qra_click_time = None
        self._qra_t_ini = None       # start of the first attempt (later than start() if interfaces are busy)
        self._qra_t_herald = None

    def update_memory(self):  # not used (no rounds are simulated)
        return True

    def emit_event(self):
        raise RuntimeError("fast BK does not emit photons")

    def received_message(self, src, msg):
        return  # BSM messages are never produced for this protocol

    def start(self):
        if self not in self.owner.protocols or not self.primary:
            return
        qc = self.owner.qchannels[self.middle]
        hop_ps = int(round(2 * qc.distance / SPEED_OF_LIGHT))   # router-router fibre delay L/c
        eta = link_eta(self.owner, self.middle)
        rule = getattr(self, "rule", None)
        requester = rule is not None and getattr(rule.action, "__name__", "") == "eg_rule_action_request"
        elapsed, n1, n2 = sample_bk(self.owner.get_generator(), eta, hop_ps, requester)
        if elapsed < 0:
            return
        self.attempts = n1 + n2 + 1
        t_ini = self.owner.timeline.now()
        k = getattr(self.owner.timeline, "qra_optical_interfaces", None)
        if k is not None:
            remote = self.owner.timeline.get_entity_by_name(self.remote_node_name)
            slots = [_earliest_slot(self.owner, k), _earliest_slot(remote, k)]
            t_ini = max([t_ini] + [_slot_free_at(s) for s in slots])
        t_herald = t_ini + elapsed
        if k is not None:
            for s in slots:
                s.append([t_herald, self])
        self._qra_t_ini, self._qra_t_herald = t_ini, t_herald
        t_click = t_herald - hop_ps // 2
        ev = Event(t_herald, Process(self, "_herald", [t_click, n1 + n2]))
        self.owner.timeline.schedule(ev)
        self.scheduled_events.append(ev)

    def _remote_protocol(self):
        node = self.owner.timeline.get_entity_by_name(self.remote_node_name)
        for p in node.protocols:
            if p.name == self.remote_protocol_name and isinstance(p, QraFastBarretKokA):
                return p
        return None

    def _qra_pending(self) -> bool:
        """True while this (primary) protocol and its peer can still herald: both not yet removed."""
        if self not in self.owner.protocols:
            return False
        node = self.owner.timeline.get_entity_by_name(self.remote_node_name)
        peers = list(node.protocols) + list(node.resource_manager.pending_protocols)
        return any(p.name == self.remote_protocol_name for p in peers)

    def _herald(self, t_click, n_fail):
        if self not in self.owner.protocols:
            return
        other = self._remote_protocol()
        if other is None:
            self._entanglement_fail()
            return
        qm = self.owner.timeline.quantum_manager
        qm.set([self.memory.qstate_key, other.memory.qstate_key], werner(self.memory.raw_fidelity))
        ctx = ctx_of(self)
        if ctx is not None and ctx.noise is not None:
            self._herald_noise(ctx.noise, other, n_fail + 1)
        if ctx is not None and hasattr(ctx.controller, "on_generation_attempts"):
            ctx.controller.on_generation_attempts(self, n_fail)
        for p in (self, other):
            p._qra_click_time = t_click
            p.memory._qra_born = t_click
            p._succeed_at(t_click)

    def _herald_noise(self, noise, other, n_attempts: int) -> None:
        """Per-attempt noise on the memories already stored at both ends, then transfer noise on the new qubits."""
        now = self.owner.timeline.now()
        if noise.per_attempt_on:
            t_ini = self._qra_t_ini if self._qra_t_ini is not None else now
            span = now - t_ini
            fresh = (self.memory, other.memory)
            for node in (self.owner, other.owner):
                for info in node.resource_manager.memory_manager:
                    mem = info.memory
                    born = getattr(mem, "_qra_born", None)
                    if mem in fresh or mem.entangled_memory["node_id"] is None or born is None or born >= now:
                        continue
                    n_eff = n_attempts if span <= 0 else n_attempts * (now - max(born, t_ini)) / span
                    noise.attempt_noise(mem, n_eff)
        if noise.transfer_fid is not None:
            for p in (self, other):
                if is_intermediate(p):
                    noise.transfer(p.memory)

    def _succeed_at(self, t_click):
        mem = self.memory
        mem.entangled_memory["node_id"] = self.remote_node_name
        mem.entangled_memory["memo_id"] = self.remote_memo_id
        mem.fidelity = mem.raw_fidelity
        if mem.coherence_time > 0 and mem.cutoff_flag:
            t_exp = max(self.owner.timeline.now(), t_click + int(mem.cutoff_ratio * mem.coherence_time * 1e12))
            if mem.expiration_event is not None:
                self.owner.timeline.remove_event(mem.expiration_event)
            ev = Event(t_exp, Process(mem, "expire", []))
            self.owner.timeline.schedule(ev)
            mem.expiration_event = ev
        ctx = ctx_of(self)
        if ctx is not None and ctx.noise is not None:
            mem._qra_last_update = t_click
            ctx.noise.decohere(mem, self.owner.timeline.now())
        metrics.record(EventTypes.EG_SUCCESS, self.owner.name, remote_node=self.remote_node_name,
                       fidelity=self.fidelity)
        if ctx is not None:
            ctx.on_generation(self, True)
        self.update_resource_manager(mem, MemoryInfo.ENTANGLED)

    def _entanglement_succeed(self):  # interface completeness
        self._succeed_at(self.owner.timeline.now())

    def _entanglement_fail(self):
        for event in self.scheduled_events:
            self.owner.timeline.remove_event(event)
        self.update_resource_manager(self.memory, MemoryInfo.RAW)
