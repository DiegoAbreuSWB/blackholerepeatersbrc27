"""Hardware/scenario parameters (see docs/physical_parameters.md for sources and sensitivity ranges)."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field, replace
from pathlib import Path

import yaml

C_FIBER_M_PER_S = 2.0e8  # SeQUeNCe SPEED_OF_LIGHT = 2e-4 m/ps (group index ~1.5)


@dataclass(frozen=True)
class HardwareProfile:
    name: str = "ideal"
    # links
    link_length_km: float = 1.0          # router-to-router fibre length (BSM station in the middle)
    attenuation_db_per_km: float = 0.0   # fibre loss coefficient alpha
    # memories (SeQUeNCe single-atom memory + Barrett-Kok)
    raw_fidelity: float = 1.0            # fidelity of the heralded elementary pair at creation
    memory_efficiency: float = 1.0       # emission + collection + coupling (+ conversion) efficiency
    memory_frequency_hz: float = 2e6     # max excitation rate
    t_coherence_s: float = -1.0          # Pauli-channel decoherence time (qra extension); <0 = none
    decoherence_errors: tuple[float, float, float] = (1 / 3, 1 / 3, 1 / 3)  # X, Y, Z weights
    memory_cutoff_s: float = -1.0        # SeQUeNCe expiry (cutoff); <0 = never expire
    memo_size: int = 4                   # memories per router
    # detectors at the BSM station
    detector_efficiency: float = 1.0
    dark_count_hz: float = 0.0
    time_resolution_ps: int = 150
    # swapping node
    swap_success_prob: float = 1.0       # P(BSM attempt yields a usable outcome); NOT a fidelity
    gate_fidelity: float = 1.0           # two-qubit depolarizing before BSM with p = 1 - gate_fidelity
    meas_fidelity: float = 1.0           # each BSM outcome bit flipped with p = 1 - meas_fidelity
    # classical processing
    classical_proc_delay_ps: int = 0
    # generation layer: "photonic" = SeQUeNCe Barrett-Kok; "fast" = calibrated fast-forward BK
    generation_model: str = "photonic"
    # nv_phenom_v2 extensions (docs/ids/07_implementation_contracts.md, Front A; defaults = legacy behaviour).
    # Memory noise "rozpedek" = Rozpedek et al., PRA 99, 052330 (2019), App. B: dephasing
    # lambda1 = (1 + e^{-a n})/2 and depolarizing lambda2 = e^{-b n}, per attempt (a0, b0) and per second (a1, b1)
    noise_model: str = "legacy"              # "legacy" (Pauli channel with t_coherence_s) | "rozpedek"
    dephasing_per_attempt: float = 0.0       # a0, applied to the memories stored at a node that attempts
    dephasing_rate_hz: float = 0.0           # a1 (1/s), every stored memory
    depolarizing_per_attempt: float = 0.0    # b0
    depolarizing_rate_hz: float = 0.0        # b1 (1/s)
    meas_error_model: str = "flip"           # "flip": bit flip 1 - F_m | "depolarizing": flip (1 - F_m)/2
    readout_noise_mode: str = "trajectory"   # "trajectory": sampled flips | "channel": Pauli channel at the destination
    transfer_fidelity: float | None = None   # electron -> 13C transfer at intermediate nodes (1-qubit depolarizing)
    optical_interfaces_per_node: int | None = None  # None = every memory emits; 1 = sequential generation per node

    @property
    def eta_half_link(self) -> float:
        """Transmissivity of the fibre between a router and the mid-point BSM station."""
        return 10 ** (-self.attenuation_db_per_km * self.link_length_km / 2 / 10)

    @property
    def eta_total(self) -> float:
        return self.memory_efficiency * self.eta_half_link * self.detector_efficiency

    def with_(self, **kw) -> "HardwareProfile":
        return replace(self, **kw)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["decoherence_errors"] = list(self.decoherence_errors)
        return d


def _is_null(v) -> bool:
    return v is None or (isinstance(v, str) and v.strip().lower() in ("", "none", "null", "~"))


def load_profile(path: str | Path) -> HardwareProfile:
    """Load a profile, coercing each value to its field type (PyYAML reads e.g. '2.0e6' as a string)."""
    from dataclasses import fields
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    hw = dict(data.get("hardware", data))
    types = {f.name: f.type for f in fields(HardwareProfile)}
    unknown = set(hw) - set(types)
    if unknown:
        raise ValueError(f"unknown hardware keys: {sorted(unknown)}")
    for k, v in hw.items():
        t = types[k]
        if k == "decoherence_errors":
            hw[k] = tuple(float(x) for x in v)
        elif t in ("float", float):
            hw[k] = float(v)
        elif t in ("int", int):
            hw[k] = int(float(v))
        elif t in ("str", str):
            hw[k] = str(v)
        elif t == "float | None":
            hw[k] = None if _is_null(v) else float(v)
        elif t == "int | None":
            hw[k] = None if _is_null(v) else int(float(v))
    return HardwareProfile(**hw)


@dataclass
class AttackConfig:
    variant: str = "none"          # none | abort | operation | control
    fraction: float = 0.2          # fraction of malicious nodes (floor(fraction * n))
    intensity: float = 1.0         # probability of acting on an eligible swap
    targeted: bool = True
    target_role: str = "initiator"  # initiator | responder | either
    report: str = "failure"        # operation variant: failure | success
    control_mode: str = "drop"     # control variant: drop | delay | flip
    control_delay_ps: int = 0
    placement: str = "random"      # random | degree | betweenness
    extra: dict = field(default_factory=dict)
