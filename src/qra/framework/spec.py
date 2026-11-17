"""Declarative scenario specs for IDS dataset campaigns (docs/ids/01 §2 module 1, docs/ids/07 Frente C).

A *campaign spec* (YAML or dict) is validated against :data:`SPEC_SCHEMA` plus a few semantic checks, then
expanded by :func:`expand_campaign` into *resolved scenario specs*: one plain dict per scenario that fully
determines it (no implicit defaults are filled in later). Expansion is the cartesian product of the
simulation factors times the seeds, in a fixed order (seeds innermost):

* ``topology`` and ``hardware`` are block factors: an object is one level, a list of objects is a factor;
* every field of ``traffic``, ``attack`` (including ``attack.schedule.onset_frac`` / ``duration_frac``,
  whose single level is a ``[lo, hi]`` range) and ``signalling`` is a factor when it is a list;
* ``observation`` holds post-processing factors (docs/ids/04 §1.2): they are applied by the exporter to the
  same simulation and are **not** expanded; scalars are normalised to one-element lists.
  :func:`observation_variants` enumerates their full factorial as scalar levels with an ``obs_id``;
* ``seeds`` is a count ``k`` (seeds ``0..k-1``) or an explicit list of seeds.

Numbers carry their unit in the field name (``*_ps``, ``*_km``, ``*_hz``, ``*_per_s``, ``*_frac``).
:func:`scenario_id` is a short SHA-256 of the canonical JSON of the *simulation* part of a resolved spec
(:func:`simulation_spec`: no campaign name, no observation levels, hardware as resolved physics);
:func:`derive_seed` gives independent per-stream seeds that depend only on the scenario seed, so that scenarios
differing only in the attack condition share topology, traffic and physical randomness (common random numbers
across conditions), except the export streams (``node_uid``, ``observation``), which also depend on
:func:`scenario_id`. :func:`split_group` is the key that train/test splits must keep whole.
"""
from __future__ import annotations

import copy
import functools
import hashlib
import itertools
import json
import math
import zlib
from pathlib import Path
from typing import Any

import jsonschema
import numpy as np
import yaml

from ..experiments.replication import GRID_SHAPES   # grid sizes accepted by make_graph
from .attacks import CONDITIONS, PLACEMENTS, SCHEDULE_MODELS, TARGET_MODES

ROOT = Path(__file__).resolve().parents[3]
SPEC_VERSION = 1


class SpecError(ValueError):
    """Raised when a campaign spec fails schema or semantic validation."""


# ---------------------------------------------------------------------------------------------
# JSON Schema
# ---------------------------------------------------------------------------------------------
def _factor(level: dict) -> dict:
    """A factor is one level or a non-empty list of distinct levels."""
    return {"oneOf": [level, {"type": "array", "items": level, "minItems": 1, "uniqueItems": True}]}


def _obs_levels(level: dict) -> dict:
    """Observation factors: one level or a non-empty list of levels (never expanded into scenarios)."""
    return {"anyOf": [level, {"type": "array", "items": level, "minItems": 1, "uniqueItems": True}]}


_FRAC = {"type": "number", "minimum": 0, "maximum": 1}
_RANGE = {"type": "array", "items": _FRAC, "minItems": 2, "maxItems": 2}
_TOPOLOGY = {
    "type": "object",
    "additionalProperties": False,
    "required": ["family", "n", "param"],
    "properties": {
        "family": {"enum": ["grid", "ba", "er", "r1r2"]},   # r1r2: benchmark ambiguity case (topologies.py)
        "n": {"type": "integer", "minimum": 2},
        "param": {"type": "number", "minimum": 0},   # grid: 0; ba: m (integer >= 1); er: p in (0, 1]
    },
}
_HARDWARE = {
    "type": "object",
    "additionalProperties": False,
    "required": ["profile", "overrides"],
    "properties": {
        "profile": {"type": "string", "pattern": r"\.ya?ml$"},
        "overrides": {"type": "object"},
    },
}

SPEC_SCHEMA: dict = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "https://qra/framework/scenario-spec/v1",
    "title": "QRA IDS campaign spec",
    "type": "object",
    "additionalProperties": False,
    "required": ["spec_version", "campaign", "topology", "hardware", "traffic", "attack", "observation",
                 "seeds", "signalling"],
    "properties": {
        "spec_version": {"const": SPEC_VERSION},
        "campaign": {"type": "string", "pattern": r"^[A-Za-z0-9_.-]+$"},
        "description": {"type": "string"},
        "topology": _factor(_TOPOLOGY),
        "hardware": _factor(_HARDWARE),
        "traffic": {
            "type": "object",
            "additionalProperties": False,
            "required": ["model", "n_requests", "rate_per_s", "window_ps", "pair_distribution"],
            "properties": {
                "model": _factor({"enum": ["poisson", "sequential"]}),
                "n_requests": _factor({"type": "integer", "minimum": 1}),
                "rate_per_s": _factor({"type": "number", "exclusiveMinimum": 0}),
                "window_ps": _factor({"type": "integer", "minimum": 1}),
                "pair_distribution": _factor({"enum": ["uniform", "hot_target"]}),
                # hot_target: the (first) attacker's target issues this fraction of the requests (exposure)
                "target_share": _factor(_FRAC),
                # destinations of the target's requests: uniform over the other nodes (default) or only those whose
                # hop-count route from the target has the (first) attacker as interior node (maximal exposure)
                "target_dest": _factor({"enum": ["uniform", "via_attacker"]}),
            },
        },
        "attack": {
            "type": "object",
            "additionalProperties": False,
            "required": ["condition", "n_attackers", "placement", "target_mode", "intensity", "schedule"],
            "properties": {
                "condition": _factor({"enum": list(CONDITIONS)}),
                "n_attackers": _factor({"type": "integer", "minimum": 0}),
                "placement": _factor({"enum": list(PLACEMENTS)}),
                "target_mode": _factor({"enum": list(TARGET_MODES)}),
                "intensity": _factor(_FRAC),
                "control_delay_ps": _factor({"type": "integer", "minimum": 0}),
                # benign controls (benign_avail / benign_integ): fault probability at the attacker's position,
                # or "matched" (incidence-matched to the attack of the same scenario, runner.matched_benign_prob)
                "benign_prob": _factor({"oneOf": [_FRAC, {"const": "matched"}]}),
                # placement "fixed": explicit attacker and target nodes (graph indices)
                "attacker_node": _factor({"type": "integer", "minimum": 0}),
                # target choice: uniform over non-attackers (legacy) or "relayed" (a source the attacker relays)
                "target_choice": _factor({"enum": ["uniform", "relayed"]}),
                "target_node": _factor({"type": "integer", "minimum": 0}),
                "schedule": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["onset_frac", "duration_frac"],
                    "properties": {"onset_frac": _factor(_RANGE), "duration_frac": _factor(_RANGE),
                                   # attacks.random_schedule; absent = "onset_range"
                                   "model": _factor({"enum": list(SCHEDULE_MODELS)})},
                },
            },
        },
        "observation": {
            "type": "object",
            "additionalProperties": False,
            "required": ["controller", "collection_delay_ps", "loss", "g3_budget"],
            "properties": {
                "controller": {"enum": ["center"]},
                "collection_delay_ps": _obs_levels({"type": "integer", "minimum": 0}),
                "loss": _obs_levels({"type": "number", "minimum": 0, "exclusiveMaximum": 1}),
                "g3_budget": _obs_levels(_FRAC),
            },
        },
        "seeds": {"oneOf": [{"type": "integer", "minimum": 1},
                            {"type": "array", "items": {"type": "integer", "minimum": 0}, "minItems": 1,
                             "uniqueItems": True}]},
        "signalling": _factor({"enum": ["causal", "omniscient"]}),
        # optional split cycle over the seed ranks (absent = runner.SPLIT_CYCLE); not part of the simulation
        "split_cycle": {"type": "array", "items": {"enum": ["train", "val", "test"]}, "minItems": 1},
        # optional (absent = hop-count shortest routes, the legacy behaviour)
        "routing": {
            "type": "object",
            "additionalProperties": False,
            "required": ["policy"],
            "properties": {
                "policy": _factor({"enum": ["shortest", "diverse"]}),
                "diverse_frac": _factor(_FRAC),
                "max_stretch": _factor({"type": "integer", "minimum": 1, "maximum": 4}),
            },
        },
    },
}

# expansion order (outermost first); seeds are always innermost
_FIELD_FACTORS = (
    ("traffic", "model"), ("traffic", "n_requests"), ("traffic", "rate_per_s"), ("traffic", "window_ps"),
    ("traffic", "pair_distribution"), ("traffic", "target_share"), ("traffic", "target_dest"),
    ("attack", "condition"), ("attack", "n_attackers"), ("attack", "placement"), ("attack", "target_mode"),
    ("attack", "intensity"), ("attack", "control_delay_ps"),
    ("attack", "schedule", "onset_frac"), ("attack", "schedule", "duration_frac"),
    ("attack", "schedule", "model"),
    ("attack", "benign_prob"), ("attack", "attacker_node"), ("attack", "target_node"), ("attack", "target_choice"),
    ("signalling",),
    ("routing", "policy"), ("routing", "diverse_frac"), ("routing", "max_stretch"),
)
_RANGE_FACTORS = {("attack", "schedule", "onset_frac"), ("attack", "schedule", "duration_frac")}


# ---------------------------------------------------------------------------------------------
# Loading and validation
# ---------------------------------------------------------------------------------------------
def _read(path_or_dict) -> dict:
    if isinstance(path_or_dict, dict):
        return copy.deepcopy(path_or_dict)
    data = yaml.safe_load(Path(path_or_dict).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SpecError(f"{path_or_dict}: top level must be a mapping")
    return data


def _schema_errors(spec: dict) -> list[str]:
    validator = jsonschema.Draft202012Validator(SPEC_SCHEMA)
    errs = sorted(validator.iter_errors(spec), key=lambda e: [str(p) for p in e.absolute_path])
    return [f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}" for e in errs]


def _semantic_errors(resolved: dict) -> list[str]:
    """Checks that JSON Schema cannot express, on one resolved scenario."""
    errs = []
    topo, att = resolved["topology"], resolved["attack"]
    fam, n, param = topo["family"], topo["n"], topo["param"]
    if fam == "grid":
        if n not in GRID_SHAPES:
            errs.append(f"topology: grid n must be one of {sorted(GRID_SHAPES)}, got {n}")
        if param != 0:
            errs.append(f"topology: grid param must be 0, got {param}")
    elif fam == "ba" and (int(param) != param or not 1 <= param < n):
        errs.append(f"topology: ba param (m) must be an integer in [1, n), got {param}")
    elif fam == "er" and not 0 < param <= 1:
        errs.append(f"topology: er param (p) must be in (0, 1], got {param}")
    elif fam == "r1r2" and n != 12:
        errs.append(f"topology: r1r2 has 12 nodes, got n={n}")
    tr = resolved["traffic"]
    if tr["pair_distribution"] == "hot_target" and "target_share" not in tr:
        errs.append("traffic: pair_distribution hot_target needs target_share")
    if tr.get("target_dest", "uniform") != "uniform" and tr["pair_distribution"] != "hot_target":
        errs.append("traffic: target_dest via_attacker needs pair_distribution hot_target")
    if att["placement"] == "fixed":
        if "attacker_node" not in att or "target_node" not in att:
            errs.append("attack: placement fixed needs attacker_node and target_node")
        elif att["n_attackers"] != 1:
            errs.append("attack: placement fixed supports n_attackers = 1")
        elif not (att["attacker_node"] < n and att["target_node"] < n) or att["attacker_node"] == att["target_node"]:
            errs.append("attack: attacker_node and target_node must be distinct nodes of the graph")
    from .attacks import BENIGN_CONDITIONS
    if att["condition"] in BENIGN_CONDITIONS and "benign_prob" not in att:
        errs.append(f"attack: condition {att['condition']} needs benign_prob")
    rt = resolved.get("routing")
    if rt is not None and rt["policy"] == "diverse" and ("diverse_frac" not in rt or "max_stretch" not in rt):
        errs.append("routing: policy diverse needs diverse_frac and max_stretch")
    if att["n_attackers"] >= n:
        errs.append(f"attack: n_attackers ({att['n_attackers']}) must be < n ({n})")
    if att["condition"] != "none" and att["n_attackers"] < 1:
        errs.append(f"attack: condition {att['condition']} needs n_attackers >= 1")
    if att["condition"] == "control_delay" and att.get("control_delay_ps", 0) <= 0:
        errs.append("attack: condition control_delay needs control_delay_ps > 0")
    for key in ("onset_frac", "duration_frac"):
        lo, hi = att["schedule"][key]
        if lo > hi:
            errs.append(f"attack/schedule/{key}: lo ({lo}) > hi ({hi})")
    return errs


def load_spec(path_or_dict) -> dict:
    """Load a campaign spec from a YAML path or a dict, validate it and return a (deep) copy.

    Raises :class:`SpecError` listing every schema violation, or every semantic violation found in the
    expanded scenarios (e.g. grid sizes, BA ``m < n``, ``n_attackers < n``, ``lo <= hi`` in ranges).
    """
    spec = _read(path_or_dict)
    errs = _schema_errors(spec)
    if errs:
        raise SpecError("invalid campaign spec:\n  " + "\n  ".join(errs))
    sem = []
    for resolved in _expand(spec, resolve_hardware=False):
        sem.extend(e for e in _semantic_errors(resolved) if e not in sem)
    if sem:
        raise SpecError("invalid campaign spec:\n  " + "\n  ".join(sem))
    return spec


# ---------------------------------------------------------------------------------------------
# Expansion
# ---------------------------------------------------------------------------------------------
def _get(d: dict, path: tuple):
    for k in path:
        d = d[k]
    return d


def _set(d: dict, path: tuple, value) -> None:
    for k in path[:-1]:
        d = d[k]
    d[path[-1]] = value


def _levels(value, is_range: bool = False) -> list:
    if is_range:
        return [list(value)] if value and not isinstance(value[0], list) else [list(v) for v in value]
    return list(value) if isinstance(value, list) else [value]


def _seeds(seeds) -> list[int]:
    return list(range(seeds)) if isinstance(seeds, int) else [int(s) for s in seeds]


def resolve_profile_path(profile: str) -> Path:
    """Profile paths in specs are relative to the project root (absolute paths are kept)."""
    p = Path(profile)
    return p if p.is_absolute() else ROOT / p


def hardware_params(hardware: dict) -> dict:
    """Profile file + overrides -> full parameter dict (``HardwareProfile.to_dict()``)."""
    from ..physical.params import load_profile
    hw = load_profile(resolve_profile_path(hardware["profile"]))
    try:
        hw = hw.with_(**hardware["overrides"])
    except TypeError as exc:
        raise SpecError(f"hardware overrides for {hardware['profile']}: {exc}") from exc
    return hw.to_dict()


def _normalise(resolved: dict) -> dict:
    """Unit-suffixed integer fields as ints, observation levels as lists, schedule ranges as floats."""
    tr, att = resolved["traffic"], resolved["attack"]
    tr["window_ps"] = int(tr["window_ps"])
    tr["n_requests"] = int(tr["n_requests"])
    att["n_attackers"] = int(att["n_attackers"])
    if "control_delay_ps" in att:
        att["control_delay_ps"] = int(att["control_delay_ps"])
    for key in ("onset_frac", "duration_frac"):
        att["schedule"][key] = [float(x) for x in att["schedule"][key]]
    obs = resolved["observation"]
    for key in ("collection_delay_ps", "loss", "g3_budget"):
        obs[key] = _levels(obs[key])
    obs["collection_delay_ps"] = [int(x) for x in obs["collection_delay_ps"]]
    resolved["topology"]["n"] = int(resolved["topology"]["n"])
    for key in ("attacker_node", "target_node"):
        if key in att:
            att[key] = int(att[key])
    if "routing" in resolved and "max_stretch" in resolved["routing"]:
        resolved["routing"]["max_stretch"] = int(resolved["routing"]["max_stretch"])
    return resolved


def _expand(spec: dict, resolve_hardware: bool) -> list[dict]:
    topo_levels = _levels(spec["topology"])
    hw_levels = _levels(spec["hardware"])
    hw_params = [hardware_params(h) if resolve_hardware else None for h in hw_levels]
    paths = [p for p in _FIELD_FACTORS if _has(spec, p)]
    field_levels = [_levels(_get(spec, p), p in _RANGE_FACTORS) for p in paths]
    base = {k: v for k, v in spec.items() if k not in ("seeds", "description")}
    out = []
    for (topo, (hw, params), combo, seed) in itertools.product(
            topo_levels, list(zip(hw_levels, hw_params)), itertools.product(*field_levels), _seeds(spec["seeds"])):
        r = copy.deepcopy(base)
        r["topology"] = copy.deepcopy(topo)
        r["hardware"] = copy.deepcopy(hw)
        if params is not None:
            r["hardware"]["params"] = params
        for p, v in zip(paths, combo):
            _set(r, p, copy.deepcopy(v))
        r["seed"] = int(seed)
        out.append(_normalise(r))
    return out


def _has(spec: dict, path: tuple) -> bool:
    d = spec
    for k in path:
        if not isinstance(d, dict) or k not in d:
            return False
        d = d[k]
    return True


def expand_campaign(spec, resolve_hardware: bool = True) -> list[dict]:
    """Validate a campaign spec (dict or path) and expand it into resolved scenario dicts.

    Each resolved dict has the same blocks as the campaign with every factor fixed to one level, plus
    ``seed`` (int). With ``resolve_hardware=True`` the hardware block also gets ``params``: the full
    profile (file + overrides) so that the dict, and its :func:`scenario_id`, captures the physics even
    if a profile file is edited later. Order: topology, hardware, traffic/attack/signalling factors in
    declaration order, seeds innermost.
    """
    spec = load_spec(spec)
    return _expand(spec, resolve_hardware)


def observation_variants(resolved: dict) -> list[dict]:
    """Every observation level of a resolved scenario, as scalar ``obs`` dicts for ``exporter.export_views``,
    each with its ``obs_id`` (docs/ids/01 §3.2). Levels combine as a full factorial (all levels applied to every
    scenario, docs/ids/04 §2; 8 per MVP scenario); order and ``obs_id`` are those of
    ``exporter.observation_levels`` (the tag that ``exporter.level_tables`` appends to table names)."""
    from .exporter import observation_levels
    return [dict(obs, obs_id=tag) for tag, obs in observation_levels(resolved["observation"])]


# ---------------------------------------------------------------------------------------------
# Identity and seeds
# ---------------------------------------------------------------------------------------------
def _canonical(obj: Any):
    if isinstance(obj, dict):
        return {str(k): _canonical(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_canonical(v) for v in obj]
    if isinstance(obj, (bool, np.bool_)):
        return bool(obj)
    if isinstance(obj, (int, np.integer)):
        return int(obj)
    if isinstance(obj, (float, np.floating)):
        x = float(obj)
        if not math.isfinite(x):
            raise ValueError(f"non-finite number in spec: {x}")
        return int(x) if x.is_integer() and abs(x) < 2**53 else x
    return obj


def canonical_json(resolved: dict) -> str:
    """Key-sorted compact JSON; integral floats are written as ints (``1.0`` and ``1`` hash alike)."""
    return json.dumps(_canonical(resolved), sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                      allow_nan=False)


# blocks that do not change what the simulator computes
_NOT_SIMULATION = ("campaign", "description", "observation", "split_cycle")


@functools.lru_cache(maxsize=64)
def _params_json(hardware_json: str) -> str:
    return canonical_json(hardware_params(json.loads(hardware_json)))


def _physics(hardware: dict) -> dict:
    """Resolved hardware parameters minus the fields at their ``HardwareProfile`` default, so that adding a
    profile field (with a default that keeps today's behaviour) leaves every id unchanged."""
    from ..physical.params import HardwareProfile
    params = hardware.get("params")
    if params is None:
        params = json.loads(_params_json(canonical_json({k: hardware[k] for k in ("profile", "overrides")})))
    default = _canonical(HardwareProfile().to_dict())
    return {k: v for k, v in _canonical(params).items() if k not in default or default[k] != v}


def simulation_spec(resolved: dict) -> dict:
    """The part of a resolved scenario that determines the simulation: no campaign name or observation levels,
    and the hardware block as its non-default physical parameters (loaded from the profile when the scenario
    was expanded with ``resolve_hardware=False``)."""
    out = {k: copy.deepcopy(v) for k, v in resolved.items() if k not in _NOT_SIMULATION}
    out["hardware"] = {"params": _physics(resolved["hardware"])}
    return out


def scenario_id(resolved: dict) -> str:
    """16 hex chars of SHA-256 over :func:`canonical_json` of :func:`simulation_spec`: the same simulation has
    the same id whatever the campaign, the observation levels or ``resolve_hardware``."""
    return hashlib.sha256(canonical_json(simulation_spec(resolved)).encode("utf-8")).hexdigest()[:16]


def split_group(resolved: dict) -> str:
    """Split group (docs/ids/04 §4): scenarios with the same seed share traffic, attacker placement, schedule
    and topology instance (:func:`derive_seed`), so a train/test split must keep each group whole."""
    return f"seed={int(resolved['seed'])}"


def twin_group(resolved: dict) -> str:
    """Twin group: scenarios that differ only in their ``attack`` block (condition, intensity, schedule, ...).
    They share the simulation seed and the traffic (:func:`derive_seed`), so their observable traces are equal
    until an attacker first acts: comparing two of them reveals which one is attacked, when and where. A
    resolved spec without some block (e.g. a release-side summary) is grouped on what it has."""
    sim = {k: copy.deepcopy(v) for k, v in resolved.items() if k not in _NOT_SIMULATION + ("attack", "runner")}
    if isinstance(sim.get("hardware"), dict):
        sim["hardware"] = {"params": _physics(sim["hardware"])}
    return "twin=" + hashlib.sha256(canonical_json(sim).encode("utf-8")).hexdigest()[:16]


STREAMS = ("topology", "attack", "schedule", "traffic", "policy", "simulation", "observation", "node_uid",
           "routing", "benign")
# export streams: they do not change the simulation, so they can differ between paired scenarios (a shared
# node -> uid permutation would let a test scenario's attacker uid be read off its training twin)
PER_SCENARIO_STREAMS = ("observation", "node_uid")


def derive_seed(resolved: dict, stream: str) -> int:
    """Independent 32-bit seed for one random stream of a scenario.

    Depends only on ``resolved["seed"]`` and the stream name: scenarios that differ only in attack
    condition (or hardware) reuse the same topology instance, attacker placement and traffic. The streams in
    :data:`PER_SCENARIO_STREAMS` also depend on :func:`scenario_id`.
    """
    if stream not in STREAMS:
        raise ValueError(f"unknown stream {stream!r}; expected one of {STREAMS}")
    entropy = [int(resolved["seed"]), zlib.crc32(stream.encode("ascii"))]
    if stream in PER_SCENARIO_STREAMS:
        sid = int(scenario_id(resolved), 16)
        entropy += [sid >> 32, sid & 0xFFFFFFFF]
    ss = np.random.SeedSequence(entropy)
    return int(ss.generate_state(1)[0])
