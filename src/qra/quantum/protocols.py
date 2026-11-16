"""qra protocol subclasses registered into SeQUeNCe's protocol registries.

With no context attached to the timeline (``tl.qra_ctx is None``) and no noise/attack configured,
these classes execute exactly the same operations, in the same order, consuming the same random
numbers as SeQUeNCe's ``BarretKokA`` / ``EntanglementSwappingA_Circuit`` /
``EntanglementSwappingB_Circuit`` (verified in tests/test_swapping_physics.py).

Hooks added:
* lazy memory decoherence and BSM gate/measurement noise (``physical.noise.NoiseModel``);
* per-request accounting of generation/swapping events (ground truth for metrics);
* malicious behaviour delegated to ``attacks.qbha`` policies installed on specific nodes.
"""
from __future__ import annotations

from sequence.components.circuit import Circuit
from sequence.entanglement_management.generation.barret_kok import BarretKokA
from sequence.entanglement_management.generation.generation_base import EntanglementGenerationA
from sequence.entanglement_management.generation.generation_message import GenerationMsgType
from sequence.entanglement_management.swapping.swapping_base import (EntanglementSwappingA,
                                                                     EntanglementSwappingB,
                                                                     EntanglementSwappingMessage,
                                                                     SwappingMsgType)
from sequence.entanglement_management.swapping.swapping_circuit import (EntanglementSwappingA_Circuit,
                                                                        EntanglementSwappingB_Circuit)
from sequence.constants import BARRET_KOK, KET_VECTOR_FORMALISM
from sequence.resource_management.memory_manager import MemoryInfo
from sequence.utils import log, metrics
from sequence.utils.metrics.event_types import EventTypes

from ..physical.noise import apply_two_qubit_depolarizing

QRA_SWAP = "qra_circuit"
QRA_BK = "qra_barret_kok"


def ctx_of(proto):
    return getattr(proto.owner.timeline, "qra_ctx", None)


def reservation_of(proto):
    rule = getattr(proto, "rule", None)
    return getattr(rule, "reservation", None) if rule is not None else None


# ---------------------------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------------------------
@EntanglementGenerationA.register(QRA_BK)
class QraBarretKokA(BarretKokA):
    """Barrett-Kok with decoherence bookkeeping: the pair is born at the round-2 detector click."""

    def received_message(self, src, msg):
        super().received_message(src, msg)
        if msg.msg_type is GenerationMsgType.MEAS_RES:
            self._qra_click_time = msg.time

    def _entanglement_succeed(self):
        ctx = ctx_of(self)
        if ctx is not None and ctx.noise is not None:
            # the pair is born at the click: set the memory clock BEFORE super() triggers the resource-manager
            # update, which decoheres the memory (audit finding F1: the previous pair's timestamp was used)
            self.memory._qra_last_update = getattr(self, "_qra_click_time", self.owner.timeline.now())
        super()._entanglement_succeed()
        if ctx is not None:
            if ctx.noise is not None:
                ctx.noise.decohere(self.memory, self.owner.timeline.now())
            ctx.on_generation(self, True)

    def _entanglement_fail(self):
        ctx = ctx_of(self)
        if ctx is not None:
            ctx.on_generation(self, False)
        super()._entanglement_fail()


# ---------------------------------------------------------------------------------------------
# Swapping
# ---------------------------------------------------------------------------------------------
@EntanglementSwappingA.register(QRA_SWAP)
class QraSwappingA(EntanglementSwappingA_Circuit):
    """Circuit-based swapping (explicit BSM on the joint density matrix) with qra hooks."""

    zz_circuit = Circuit(2)        # wrong-basis measurement used by the QBHA-operation variant
    zz_circuit.measure(0)
    zz_circuit.measure(1)

    def start(self) -> None:
        ctx = ctx_of(self)
        self.qbha_triggered = False
        self.qbha_stage = None
        self.natural_success = None
        policy = None
        if ctx is not None:
            ctx.pre_swap(self)
            policy = ctx.attack_policy(self.owner.name)
        decision = policy.decide(self) if policy is not None else None
        self._run(ctx, decision, policy)
        if ctx is not None:
            ctx.on_swap(self, decision)

    # -- core ------------------------------------------------------------------------------
    def _run(self, ctx, decision, policy):
        log.logger.info(f"{self.owner.name} middle protocol start with ends {self.left_node}, {self.right_node}")
        assert self.left_memo.fidelity > 0 and self.right_memo.fidelity > 0
        assert self.left_memo.entangled_memory["node_id"] == self.left_node
        assert self.right_memo.entangled_memory["node_id"] == self.right_node
        gen = self.owner.get_generator()
        qm = self.owner.timeline.quantum_manager
        lk, rk = self.left_memo.qstate_key, self.right_memo.qstate_key
        noise = ctx.noise if ctx is not None else None

        # natural (physical) success coin: drawn identically in honest and malicious executions
        self.natural_success = gen.random() < self.success_probability()
        send_l = send_r = True
        delay_l = delay_r = 0
        if self.natural_success:
            fidelity = self.updated_fidelity(self.left_memo.fidelity, self.right_memo.fidelity)
            expire_time = min(self.left_memo.get_expire_time(), self.right_memo.get_expire_time())
            meas_samp = gen.random()

            if decision == "abort":
                # QBHA-abort: no BSM is executed; failure is reported (pairs are still consumed)
                self.qbha_triggered, self.qbha_stage = True, "abort_before_bsm"
                ok = False
            elif decision == "operation":
                # QBHA-operation: replaces the Bell measurement by a Z⊗Z measurement (no CNOT/H)
                self.qbha_triggered, self.qbha_stage = True, "wrong_basis_measurement"
                res = qm.run_circuit(self.zz_circuit, [lk, rk], meas_samp)
                meas_res = [res[lk], res[rk]]
                ok = policy.report_success
            else:
                if noise is not None and noise.gate_fid < 1:
                    apply_two_qubit_depolarizing(qm, [lk, rk], 1 - noise.gate_fid)
                res = qm.run_circuit(self.circuit, [lk, rk], meas_samp)
                meas_res = [res[lk], res[rk]]
                if noise is not None and noise.meas_fid < 1:
                    meas_res = [b ^ int(gen.random() < 1 - noise.meas_fid) for b in meas_res]
                ok = True
                if decision == "control":
                    self.qbha_triggered = True
                    mode = policy.control_mode
                    self.qbha_stage = f"control_{mode}"
                    if mode == "drop":
                        send_l = send_r = False
                    elif mode == "delay":
                        delay_l = delay_r = policy.control_delay_ps
                    elif mode == "flip":
                        meas_res = [meas_res[0] ^ 1, meas_res[1]]
            if ok:
                metrics.record(EventTypes.ES_SUCCESS, self.owner.name, left_node=self.left_node,
                               right_node=self.right_node, fidelity=fidelity)
                self.is_success = True
                msg_l = EntanglementSwappingMessage(SwappingMsgType.SWAP_RES, self.left_protocol_name,
                                                    fidelity=fidelity,
                                                    remote_node=self.right_memo.entangled_memory["node_id"],
                                                    remote_memo=self.right_memo.entangled_memory["memo_id"],
                                                    expire_time=expire_time, meas_res=[])
                msg_r = EntanglementSwappingMessage(SwappingMsgType.SWAP_RES, self.right_protocol_name,
                                                    fidelity=fidelity,
                                                    remote_node=self.left_memo.entangled_memory["node_id"],
                                                    remote_memo=self.left_memo.entangled_memory["memo_id"],
                                                    expire_time=expire_time, meas_res=meas_res)
            else:
                metrics.record(EventTypes.ES_FAILURE, self.owner.name, left_node=self.left_node,
                               right_node=self.right_node)
                msg_l = EntanglementSwappingMessage(SwappingMsgType.SWAP_RES, self.left_protocol_name, fidelity=0)
                msg_r = EntanglementSwappingMessage(SwappingMsgType.SWAP_RES, self.right_protocol_name, fidelity=0)
        else:
            log.logger.info(f"{self.name} swapping failed")
            metrics.record(EventTypes.ES_FAILURE, self.owner.name, left_node=self.left_node, right_node=self.right_node)
            msg_l = EntanglementSwappingMessage(SwappingMsgType.SWAP_RES, self.left_protocol_name, fidelity=0)
            msg_r = EntanglementSwappingMessage(SwappingMsgType.SWAP_RES, self.right_protocol_name, fidelity=0)

        if send_l:
            self.owner.send_message(self.left_node, msg_l, sender_delay=delay_l)
        if send_r:
            self.owner.send_message(self.right_node, msg_r, sender_delay=delay_r)
        self.update_resource_manager(self.left_memo, MemoryInfo.RAW)
        self.update_resource_manager(self.right_memo, MemoryInfo.RAW)


@EntanglementSwappingB.register(QRA_SWAP)
class QraSwappingB(EntanglementSwappingB_Circuit):
    def received_message(self, src, msg):
        ctx = ctx_of(self)
        if ctx is not None and ctx.noise is not None and msg.fidelity > 0:
            now = self.owner.timeline.now()
            ctx.noise.decohere(self.memory, now)
        super().received_message(src, msg)
        if ctx is not None:
            if ctx.noise is not None and self.memory.entangled_memory["node_id"] is not None:
                ctx.noise.touch(self.memory, self.owner.timeline.now())
            ctx.on_swap_b(self, src, msg)


def use_qra_protocols(generation: str = "photonic") -> None:
    """Switch SeQUeNCe's factories to the qra classes. generation: 'photonic' (SeQUeNCe BK) or 'fast'."""
    EntanglementSwappingA.set_formalism(QRA_SWAP)
    EntanglementSwappingB.set_formalism(QRA_SWAP)
    if generation == "fast":
        from .fast_generation import QRA_FAST_BK
        EntanglementGenerationA.set_global_type(QRA_FAST_BK)
    elif generation == "photonic":
        EntanglementGenerationA.set_global_type(QRA_BK)
    else:
        raise ValueError(generation)


def use_sequence_protocols() -> None:
    EntanglementSwappingA.set_formalism(KET_VECTOR_FORMALISM)
    EntanglementSwappingB.set_formalism(KET_VECTOR_FORMALISM)
    EntanglementGenerationA.set_global_type(BARRET_KOK)
