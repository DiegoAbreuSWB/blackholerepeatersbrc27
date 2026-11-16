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
