"""Paired replication experiments across modelling levels (A-orig, A-swap, B, C).

A *scenario* (topology, parameter, n, seed) fixes, with independent seed streams:
  graph (topology stream), attackers + targets (attack stream), request list (traffic stream).
Every level and both arms (baseline / attack) of a scenario use the same graph, attackers, targets and
requests, so baseline and attack are *paired* per scenario, unlike the original study. Common random numbers
per request (identical physical randomness in both arms) hold exactly only for B_crn, B_crn_p1 and the C levels (``reseed_modulo``);
in A_orig, A_swap and B the arms share the event seed but their random streams diverge after the first
attack-dependent draw (audit findings E2/M4).

Per-request rows are written to results/raw/<experiment>/<level>/<series>_n<n>_s<seed>.csv.gz, each with a
sidecar ``.manifest.json`` (content key, code hash, versions, data hash; see qra.metrics.provenance).
"""
from __future__ import annotations

import os
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

from ..attacks.qbha import select_attackers, select_targets
from ..metrics.provenance import cache_status, reuse_allowed, write_sidecar
from ..physical.params import HardwareProfile, load_profile
from ..routing.hops import HopRouting
from .level_a import sample_pairs_original, simulate_orig, simulate_swap

ROOT = Path(__file__).resolve().parents[3]
GRID_SHAPES = {12: (3, 4), 24: (4, 6), 36: (6, 6), 48: (6, 8), 60: (6, 10), 72: (8, 9), 84: (7, 12), 96: (8, 12)}
SIZES = tuple(GRID_SHAPES)
SERIES = (("grid", 0), ("ba", 1), ("ba", 3), ("ba", 5), ("er", 0.1), ("er", 0.3), ("er", 0.5))
TOPO_CODE = {"grid": 1, "ba": 2, "er": 3}


def series_name(topo, param) -> str:
    return "grid" if topo == "grid" else f"{topo}{param}"


def make_graph(topo: str, n: int, param, seed: int) -> nx.Graph:
    if topo == "grid":
        g = nx.grid_2d_graph(*GRID_SHAPES[n])
    elif topo == "ba":
        g = nx.barabasi_albert_graph(n, int(param), seed=seed)
    elif topo == "er":
        g = nx.erdos_renyi_graph(n, float(param), seed=seed)
    else:
        raise ValueError(topo)
    return nx.convert_node_labels_to_integers(g, ordering="sorted")


@dataclass
class Scenario:
    topo: str
    param: float
    n: int
    seed: int
    graph: nx.Graph
    attackers: list
    targets: dict
    pairs: list
    event_seed: int

    @property
    def series(self):
        return series_name(self.topo, self.param)


def make_scenario(topo, param, n, seed, frac=0.2, n_requests=100, placement="random") -> Scenario:
    ss = np.random.SeedSequence([seed, n, TOPO_CODE[topo], int(round(float(param) * 10))])
    s_topo, s_att, s_traffic, s_events = ss.spawn(4)
    g = make_graph(topo, n, param, int(s_topo.generate_state(1)[0]))
    rng_att = np.random.default_rng(s_att)
    attackers = [int(a) for a in select_attackers(g, frac, rng_att, placement)]
    targets = {a: int(t) for a, t in select_targets(g, attackers, rng_att).items()}
    pairs = sample_pairs_original(g, attackers, n_requests, np.random.default_rng(s_traffic))
    return Scenario(topo, param, n, seed, g, attackers, targets, pairs, int(s_events.generate_state(1)[0]))


def eligible_flags(scn: Scenario, routing: HopRouting) -> list[int]:
    """Request is eligible if an interior node of its route is an attacker whose target is the source."""
    out = []
    for a, b in scn.pairs:
        rt = routing.route(a, b)
        out.append(int(bool(rt) and any(v in scn.targets and scn.targets[v] == a for v in rt[1:-1])))
    return out


# ---------------------------------------------------------------------------------------------
# Level runners: return per-request DataFrame with columns epoch in {baseline, attack}
# ---------------------------------------------------------------------------------------------
def run_level(level: str, scn: Scenario, hw: HardwareProfile | None = None, intensity: float = 0.5,
              variant: str = "abort", window_ps: int | None = None, budget: int = 2) -> pd.DataFrame:
    routing = HopRouting(scn.graph)
    elig = eligible_flags(scn, routing)
    frames = []
    if level == "A_orig":
        for epoch, attack in (("baseline", False), ("attack", True)):
            rows = simulate_orig(scn.graph, scn.attackers, scn.targets, scn.pairs,
                                 np.random.default_rng(scn.event_seed), attack=attack)
            df = pd.DataFrame(rows)
            df["epoch"] = epoch
            frames.append(df)
    elif level == "A_swap":
        for epoch, attack in (("baseline", False), ("attack", True)):
            rows = simulate_swap(scn.graph, scn.attackers, scn.targets, scn.pairs,
                                 np.random.default_rng(scn.event_seed), attack=attack, intensity=intensity,
                                 budget=budget, routing=routing)
            df = pd.DataFrame(rows)
            df["epoch"] = epoch
            frames.append(df)
    elif level.startswith(("B", "C")):
        from .sequence_net import RunSpec, node_name, run_sequence
        policies = {a: dict(variant=variant, targets=frozenset({node_name(scn.targets[a])}), intensity=intensity,
                            seed=scn.event_seed % (2**31) + a) for a in scn.attackers}
        k = len(scn.pairs)
        crn = "_crn" in level or level.startswith("C")   # C* always use common random numbers
        spec = RunSpec(scn.graph, hw, scn.pairs + scn.pairs, seed=scn.event_seed % 100_000, policies=policies,
                       attack_from_request=k, window_ps=window_ps or 10**10, slot_ps=10**9,
                       swap_failure_budget=budget, reseed_modulo=k if crn else None)
        ctrl, _ = run_sequence(spec)
        df = pd.DataFrame(ctrl.results())
        df["epoch"] = np.where(df.rid < k, "baseline", "attack")
        df["rid"] = df.rid % k
        df["success"] = (df.outcome == "SUCCESS").astype(int)
        frames.append(df)
    else:
        raise ValueError(level)
    out = pd.concat(frames, ignore_index=True)
    out["eligible"] = out.rid.map(dict(enumerate(elig)))
    out["level"], out["series"], out["n"], out["seed"] = level, scn.series, scn.n, scn.seed
    out["n_attackers"] = len(scn.attackers)
    return out


# ---------------------------------------------------------------------------------------------
# Batch execution
# ---------------------------------------------------------------------------------------------
LEVEL_PROFILES = {
    "A_orig": None,
    "A_swap": None,
    "B": ("configs/ideal.yaml", {"swap_success_prob": 0.8}, 10**10),      # 10 ms window
    "B_crn": ("configs/ideal.yaml", {"swap_success_prob": 0.8}, 10**10),  # B with per-request common random numbers
    "C": ("configs/realistic.yaml", {}, 10**12),                          # 1 s window
    "C_degraded": ("configs/degraded.yaml", {}, 10**12),
    # audit P1 follow-ups (matched C subset only)
    "B_crn_p1": ("configs/ideal.yaml", {"swap_success_prob": 1.0}, 10**10),  # no natural swap failures
    "C_v2": ("configs/nv_phenom_v2.yaml", {}, 10**12),                    # phenomenological NV-inspired profile
}


def task_spec(args, hw: HardwareProfile | None, window) -> dict:
    """Everything that determines a replication task's output (the content-key input)."""
    exp, level, topo, param, n, seed, intensity, variant, frac, placement, overrides = args
    return dict(kind="replication", exp=exp, level=level, topo=topo, param=param, n=n, seed=seed,
                intensity=intensity, variant=variant, frac=frac, placement=placement, overrides=overrides or {},
                hardware=asdict(hw) if hw is not None else None, window_ps=window)


def _task(args):
    exp, level, topo, param, n, seed, intensity, variant, frac, placement, overrides = args
    out = ROOT / "results" / "raw" / exp / level / f"{series_name(topo, param)}_n{n}_s{seed}.csv.gz"
    t0 = time.time()
    try:
        hw, window = None, None
        prof = LEVEL_PROFILES.get(level.split("@")[0])
        if prof is not None:
            hw = load_profile(ROOT / prof[0]).with_(**prof[1], **(overrides or {}))
            window = prof[2]
        spec = task_spec(args, hw, window)
        status = cache_status(out, spec)
        if reuse_allowed(status):
            return str(out), 0.0, f"cached({status})"
        scn = make_scenario(topo, param, n, seed, frac=frac, placement=placement)
        df = run_level(level.split("@")[0], scn, hw, intensity=intensity, variant=variant, window_ps=window)
        df["wall_s"] = time.time() - t0
        df["intensity"], df["variant"], df["frac"], df["placement"] = intensity, variant, frac, placement
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_name(out.name + ".tmp")
        df.to_csv(tmp, index=False, compression="gzip")
        os.replace(tmp, out)          # atomic: an interrupted task never leaves a "finished" file
        write_sidecar(out, spec, {"wall_s": time.time() - t0, "replaced": status})
        return str(out), time.time() - t0, "ok" if status == "missing" else f"ok(recomputed {status})"
    except Exception:
        return str(out), time.time() - t0, "ERROR " + traceback.format_exc()


def run_batch(tasks: list[tuple], workers: int | None = None, log_path: Path | None = None):
    workers = workers or max(1, (os.cpu_count() or 2) - 1)
    log_path = log_path or ROOT / "results" / "raw" / "batch.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    # bounded in-flight window (submitting tens of thousands of futures at once breaks the pool on
    # Windows: WinError 6 in the call queue); a broken pool is rebuilt and unfinished tasks resubmitted
    from concurrent.futures import FIRST_COMPLETED, wait
    from concurrent.futures.process import BrokenProcessPool
    done = 0
    pending = list(tasks)[::-1]
    with open(log_path, "a", encoding="utf-8") as log:
        while pending:
            ex = ProcessPoolExecutor(max_workers=workers)
            inflight = {}
            try:
                while pending or inflight:
                    while pending and len(inflight) < 3 * workers:
                        t = pending.pop()
                        inflight[ex.submit(_task, t)] = t
                    finished, _ = wait(list(inflight), return_when=FIRST_COMPLETED)
                    for f in finished:
                        t = inflight.pop(f)
                        path, dt, status = f.result()
                        done += 1
                        log.write(f"{time.strftime('%H:%M:%S')} {done}/{len(tasks)} {dt:7.1f}s "
                                  f"{status[:2000]} {path}\n")
                        log.flush()
            except BrokenProcessPool:
                log.write(f"{time.strftime('%H:%M:%S')} pool broken; resubmitting {len(inflight)} tasks\n")
                log.flush()
                pending.extend(inflight.values())
            finally:
                ex.shutdown(wait=False, cancel_futures=True)
    return done
