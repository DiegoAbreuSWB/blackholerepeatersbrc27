"""Controlled A—R—B swapping harness on top of unmodified SeQUeNCe protocol classes.

The two elementary pairs are written directly into the quantum manager (this isolates the swapping
step; generation is validated separately in the full-stack tests). Protocol instances are created
with SeQUeNCe's own factories (``EntanglementSwappingA.create`` / ``EntanglementSwappingB.create``),
paired exactly as the resource manager would pair them, and driven by the discrete-event timeline.

There is deliberately **no quantum channel** between any nodes and no classical channel A—B.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from sequence.components.optical_channel import ClassicalChannel
from sequence.constants import DENSITY_MATRIX_FORMALISM
from sequence.entanglement_management.swapping.swapping_base import (EntanglementSwappingA,
                                                                     EntanglementSwappingB)
from sequence.kernel.event import Event
from sequence.kernel.process import Process
from sequence.kernel.timeline import Timeline
from sequence.topology.node import QuantumRouter

from ..quantum.bell import bell_dm


@dataclass
class ARB:
    tl: Timeline
    A: QuantumRouter
    R: QuantumRouter
    B: QuantumRouter
    mem_A: object
    mem_R1: object
    mem_R2: object
    mem_B: object
    esa: object = None
    esb_a: object = None
    esb_b: object = None
    t_swap: int = 0
    cc_delay: dict = field(default_factory=dict)


def _cc(tl, src, dst, delay_ps):
    ch = ClassicalChannel(f"cc-{src.name}-{dst.name}", tl, distance=1, delay=delay_ps)
    ch.set_ends(src, dst.name)
    return ch


def build_arb(seed: int = 0, delay_ar_ps: int = 5 * 10**6, delay_rb_ps: int = 7 * 10**6,
              formalism: str = DENSITY_MATRIX_FORMALISM) -> ARB:
    """Three routers A, R, B with classical channels A<->R and R<->B only (asymmetric delays)."""
    tl = Timeline(formalism=formalism)
    A = QuantumRouter("A", tl, memo_size=1)
    R = QuantumRouter("R", tl, memo_size=2)
    B = QuantumRouter("B", tl, memo_size=1)
    for i, n in enumerate((A, R, B)):
        n.set_seed(seed * 10 + i)
    _cc(tl, A, R, delay_ar_ps)
    _cc(tl, R, A, delay_ar_ps)
    _cc(tl, R, B, delay_rb_ps)
    _cc(tl, B, R, delay_rb_ps)
    tl.init()
    mA = A.get_components_by_type("MemoryArray")[0][0]
    mR1, mR2 = R.get_components_by_type("MemoryArray")[0][0], R.get_components_by_type("MemoryArray")[0][1]
    mB = B.get_components_by_type("MemoryArray")[0][0]
    return ARB(tl, A, R, B, mA, mR1, mR2, mB, cc_delay={"AR": delay_ar_ps, "RB": delay_rb_ps})


def _entangle(node_x, mem_x, node_y, mem_y, rho, fidelity_label, tl):
    tl.quantum_manager.set([mem_x.qstate_key, mem_y.qstate_key], np.asarray(rho, dtype=complex))
    for nd, m, other_nd, other_m in ((node_x, mem_x, node_y, mem_y), (node_y, mem_y, node_x, mem_x)):
        m.entangled_memory = {"node_id": other_nd.name, "memo_id": other_m.name}
        m.fidelity = fidelity_label
        info = nd.resource_manager.memory_manager.get_info_by_memory(m)
        info.to_entangled()


def prepare_pairs(arb: ARB, rho_ar=None, rho_rb=None, label_fidelity: float = 1.0,
                  make_ar: bool = True, make_rb: bool = True) -> None:
    rho_ar = bell_dm("phi+") if rho_ar is None else rho_ar
    rho_rb = bell_dm("phi+") if rho_rb is None else rho_rb
    if make_ar:
        _entangle(arb.A, arb.mem_A, arb.R, arb.mem_R1, rho_ar, label_fidelity, arb.tl)
    if make_rb:
        _entangle(arb.R, arb.mem_R2, arb.B, arb.mem_B, rho_rb, label_fidelity, arb.tl)


def install_swap(arb: ARB, success_prob: float = 1.0, t_swap_ps: int = 10**6,
                 esa_cls=None, esb_cls=None, **esa_kwargs) -> None:
    """Create and pair ESA (on R) and ESB (on A and B) and schedule ESA.start at t_swap_ps."""
    if esa_cls is None:
        esa = EntanglementSwappingA.create(arb.R, "ESA.R", arb.mem_R1, arb.mem_R2, success_prob, **esa_kwargs)
    else:
        esa = esa_cls(arb.R, "ESA.R", arb.mem_R1, arb.mem_R2, success_prob, **esa_kwargs)
    mk_b = esb_cls or EntanglementSwappingB.create
    esb_a = mk_b(arb.A, "ESB.A", arb.mem_A)
    esb_b = mk_b(arb.B, "ESB.B", arb.mem_B)
    esa.set_others(esb_a.name, "A", [arb.mem_A.name])
    esa.set_others(esb_b.name, "B", [arb.mem_B.name])
    esb_a.set_others(esa.name, "R", [arb.mem_R1.name])
    esb_b.set_others(esa.name, "R", [arb.mem_R2.name])
    for node, proto, mems in ((arb.R, esa, (arb.mem_R1, arb.mem_R2)), (arb.A, esb_a, (arb.mem_A,)),
                              (arb.B, esb_b, (arb.mem_B,))):
        node.protocols.append(proto)
        for m in mems:
            m.detach(m.memory_array)
            m.attach(proto)
    arb.tl.schedule(Event(t_swap_ps, Process(esa, "start", [])))
    arb.esa, arb.esb_a, arb.esb_b, arb.t_swap = esa, esb_a, esb_b, t_swap_ps
