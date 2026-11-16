"""Non-invasive event tracer for SeQUeNCe entanglement generation and swapping.

The tracer wraps protocol methods (calling the original implementation unchanged) and records,
for every relevant event, the simulation timestamp, the memories involved, the measured BSM
outcome and the *actual* two-qubit states read from the quantum manager before and after the
operation. It never modifies protocol behaviour.

Usage::

    with Tracer() as tr:
        tl.run()
    df = tr.dataframe()
"""
from __future__ import annotations

import itertools
from typing import Any

from sequence.entanglement_management.generation.barret_kok import BarretKokA
from sequence.entanglement_management.generation.generation_base import EntanglementGenerationA
from sequence.entanglement_management.swapping.swapping_base import EntanglementSwappingA, EntanglementSwappingB
from sequence.entanglement_management.swapping.swapping_circuit import (EntanglementSwappingA_Circuit,
                                                                        EntanglementSwappingB_Circuit)

from .bell import summarize
from .probe import pair_density


def _request_id(protocol) -> Any:
    rule = getattr(protocol, "rule", None)
    res = getattr(rule, "reservation", None) if rule is not None else None
    return getattr(res, "identity", None) if res is not None else None


def _mem(tl, name):
    return tl.get_entity_by_name(name) if name else None


def _summ(tl, m1, m2, prefix):
    if m1 is None or m2 is None:
        return {}
    s = summarize(pair_density(tl, m1, m2))
    return {f"{prefix}_{k}": v for k, v in s.items()}


class Tracer:
    """Context manager installing read-only wrappers around SeQUeNCe protocol methods."""

    _active: "Tracer | None" = None

    def __init__(self, record_states: bool = True):
        self.records: list[dict[str, Any]] = []
        self.record_states = record_states
        self._counter = itertools.count()
        self._saved: list[tuple[type, str, Any]] = []

    # -- patching ---------------------------------------------------------------------------
    def _patch(self, cls, name, factory):
        orig = cls.__dict__[name]
        self._saved.append((cls, name, orig))
        setattr(cls, name, factory(orig))

    def __enter__(self):
        assert Tracer._active is None, "nested tracers are not supported"
        Tracer._active = self
        self._patch(BarretKokA, "_entanglement_succeed", self._f_eg_succeed)
        self._patch(EntanglementGenerationA, "_entanglement_fail", self._f_eg_fail)
        self._patch(EntanglementSwappingA_Circuit, "start", self._f_esa_start)
        self._patch(EntanglementSwappingB_Circuit, "received_message", self._f_esb_recv)
        return self

    def patch_class(self, cls):
        """Also trace a subclass that overrides start/received_message (e.g. malicious variants)."""
        if issubclass(cls, EntanglementSwappingA) and "start" in cls.__dict__:
            self._patch(cls, "start", self._f_esa_start)
        if issubclass(cls, EntanglementSwappingB) and "received_message" in cls.__dict__:
            self._patch(cls, "received_message", self._f_esb_recv)

    def __exit__(self, *exc):
        for cls, name, orig in reversed(self._saved):
            setattr(cls, name, orig)
        self._saved.clear()
        Tracer._active = None
        return False

    # -- wrapper factories ------------------------------------------------------------------
    def _f_eg_succeed(self, orig):
        tracer = self

        def wrapper(proto):
            orig(proto)
            tl = proto.owner.timeline
            rec = dict(event="EG_SUCCESS", node=proto.owner.name, memory=proto.memory.name,
                       remote_node=proto.remote_node_name, remote_memo=proto.remote_memo_id)
            if tracer.record_states:
                rec.update(_summ(tl, proto.memory, _mem(tl, proto.remote_memo_id), "pair"))
            tracer._add(proto, rec)
        return wrapper

    def _f_eg_fail(self, orig):
        tracer = self

        def wrapper(proto):
            tracer._add(proto, dict(event="EG_FAIL", node=proto.owner.name, memory=proto.memory.name,
                                    remote_node=proto.remote_node_name, ent_round=proto.ent_round,
                                    primary=proto.primary))
            orig(proto)
        return wrapper

    def _f_esa_start(self, orig):
        tracer = self

        def wrapper(proto):
            if getattr(proto, "_qra_tracing", False):  # re-entrant call from a traced subclass
                return orig(proto)
            proto._qra_tracing = True
            tl = proto.owner.timeline
            lm, rm = proto.left_memo, proto.right_memo
            l_rem = _mem(tl, lm.entangled_memory["memo_id"])
            r_rem = _mem(tl, rm.entangled_memory["memo_id"])
            rec = dict(event="ES_A", node=proto.owner.name, left_node=proto.left_node,
                       right_node=proto.right_node, left_memo=lm.name, right_memo=rm.name,
                       left_remote_memo=getattr(l_rem, "name", None),
                       right_remote_memo=getattr(r_rem, "name", None),
                       success_prob=proto.success_probability(), protocol_class=type(proto).__name__)
            if tracer.record_states:
                rec.update(_summ(tl, l_rem, lm, "pre_left"))
                rec.update(_summ(tl, rm, r_rem, "pre_right"))
                rec.update(_summ(tl, l_rem, r_rem, "pre_ends"))
            # capture BSM outcomes from the quantum manager without altering them
            qm = tl.quantum_manager
            captured: list = []
            orig_run = qm.run_circuit

            def run_capture(circuit, keys, meas_samp=None):
                res = orig_run(circuit, keys, meas_samp)
                if len(circuit.measured_qubits) == 2:
                    captured.append([res.get(k) for k in keys])
                return res

            qm.run_circuit = run_capture
            try:
                orig(proto)
            finally:
                del qm.run_circuit
                proto._qra_tracing = False
            rec["is_success"] = bool(proto.is_success)
            rec["meas_res"] = "".join(map(str, captured[-1])) if captured else ""
            rec["bsm_executed"] = bool(captured)
            rec["left_memo_reset"] = lm.entangled_memory["node_id"] is None and lm.fidelity == 0
            rec["right_memo_reset"] = rm.entangled_memory["node_id"] is None and rm.fidelity == 0
            for attr in ("qbha_triggered", "qbha_stage"):
                if hasattr(proto, attr):
                    rec[attr] = getattr(proto, attr)
            if tracer.record_states and l_rem is not None and r_rem is not None:
                rec.update(_summ(tl, l_rem, r_rem, "post_ends_uncorrected"))
            tracer._add(proto, rec)
        return wrapper

    def _f_esb_recv(self, orig):
        tracer = self

        def wrapper(proto, src, msg):
            if getattr(proto, "_qra_tracing", False):
                return orig(proto, src, msg)
            proto._qra_tracing = True
            tl = proto.owner.timeline
            mem = proto.memory
            rec = dict(event="ES_B", node=proto.owner.name, src=src, memory=mem.name,
                       msg_fidelity=msg.fidelity, msg_meas_res="".join(map(str, msg.meas_res or [])),
                       msg_remote_node=getattr(msg, "remote_node", None),
                       msg_remote_memo=getattr(msg, "remote_memo", None),
                       msg_expire_time=getattr(msg, "expire_time", None),
                       protocol_class=type(proto).__name__)
            remote = _mem(tl, rec["msg_remote_memo"])
            if tracer.record_states and remote is not None:
                rec.update(_summ(tl, mem, remote, "pre"))
            try:
                orig(proto, src, msg)
            finally:
                proto._qra_tracing = False
            rec["accepted"] = (mem.entangled_memory["node_id"] is not None
                               and mem.entangled_memory["node_id"] == rec["msg_remote_node"])
            rec["label_fidelity"] = mem.fidelity
            if tracer.record_states and remote is not None:
                rec.update(_summ(tl, mem, remote, "post"))
            tracer._add(proto, rec)
        return wrapper

    # -- records ----------------------------------------------------------------------------
    def _add(self, proto, rec):
        rec["event_id"] = next(self._counter)
        rec["t_ps"] = proto.owner.timeline.now()
        rec["request_id"] = _request_id(proto)
        self.records.append(rec)

    def dataframe(self):
        import pandas as pd
        return pd.DataFrame(self.records)

    def events(self, kind: str) -> list[dict[str, Any]]:
        return [r for r in self.records if r["event"] == kind]
