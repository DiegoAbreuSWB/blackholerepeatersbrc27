"""Monitoring experiment: long epochs in SeQUeNCe, then detectors scored against ground truth.

Each run: 2K requests on one network; requests [0, K) are clean, [K, 2K) are under attack.
Saved per run (results/raw/monitoring/<variant>/<series>_n<n>_s<seed>_*.csv.gz):
  requests: per-request outcome, delivered Bell fidelities (observable through tomography only)
  swaps:    per swap: node, request id, *reported* success (observable); ground truth columns
            (natural_success, triggered, eligible) are kept for scoring and never used by detectors
  truth:    attackers and their targets
"""
from __future__ import annotations

import time
import traceback
from pathlib import Path

import numpy as np
import pandas as pd

from ..experiments.replication import ROOT, make_scenario, series_name
from ..metrics.provenance import cache_status, reuse_allowed, write_sidecar
from ..physical.params import load_profile

VARIANTS = {
    "abort_i0.5": dict(variant="abort", intensity=0.5),
    "abort_i1.0": dict(variant="abort", intensity=1.0),
    "operation_success": dict(variant="operation", intensity=1.0, report_success=True),
    "control_flip": dict(variant="control", intensity=1.0, control_mode="flip"),
    "control_drop": dict(variant="control", intensity=1.0, control_mode="drop"),
}


def run_monitoring_task(args):
    vname, topo, param, n, seed, K, profile, overrides = args
    base = ROOT / "results" / "raw" / "monitoring" / vname / f"{series_name(topo, param)}_n{n}_s{seed}"
    done = Path(str(base) + "_requests.csv.gz")
    spec = dict(kind="monitoring", variant=vname, attack=VARIANTS[vname], topo=topo, param=param, n=n, seed=seed,
                K=K, profile=str(profile), overrides=overrides or {})
    status = cache_status(done, spec)
    if reuse_allowed(status):
        return str(base), 0.0, f"cached({status})"
    t0 = time.time()
    try:
        from ..experiments.level_a import sample_pairs_original
        from ..experiments.sequence_net import RunSpec, node_name, run_sequence
        scn = make_scenario(topo, param, n, seed, n_requests=K)
        # epoch 2 (attack): fresh requests on the same graph and attackers, same sampling rules
        pairs = scn.pairs + sample_pairs_original(scn.graph, scn.attackers, K, np.random.default_rng(seed + 777))
        hw = load_profile(ROOT / profile).with_(**(overrides or {}))
        v = dict(VARIANTS[vname])
        policies = {a: dict(targets=frozenset({node_name(scn.targets[a])}), seed=seed * 1000 + a, **v)
                    for a in scn.attackers}
        spec = RunSpec(scn.graph, hw, pairs, seed=scn.event_seed % 100_000, policies=policies,
                       attack_from_request=K, window_ps=10**10 if hw.generation_model == "photonic" else 10**12,
                       slot_ps=10**9, swap_failure_budget=2)
        ctrl, _ = run_sequence(spec)
        req = pd.DataFrame(ctrl.results())
        req["epoch"] = np.where(req.rid < K, "clean", "attack")
        req["success"] = (req.outcome == "SUCCESS").astype(int)
        sw = pd.DataFrame(ctrl.swap_log)
        truth = pd.DataFrame({"attacker": [node_name(a) for a in scn.attackers],
                              "target": [node_name(scn.targets[a]) for a in scn.attackers]})
        base.parent.mkdir(parents=True, exist_ok=True)
        import os
        sw.to_csv(str(base) + "_swaps.csv.gz", index=False, compression="gzip")
        truth.to_csv(str(base) + "_truth.csv", index=False)
        # the requests file marks completion: write it last and atomically
        req.to_csv(str(base) + "_requests.csv.gz.tmp", index=False, compression="gzip")
        os.replace(str(base) + "_requests.csv.gz.tmp", str(base) + "_requests.csv.gz")
        write_sidecar(done, spec, {"wall_s": time.time() - t0, "replaced": status,
                                   "companions": {"swaps": base.name + "_swaps.csv.gz", "truth": base.name + "_truth.csv"}})
        return str(base), time.time() - t0, "ok" if status == "missing" else f"ok(recomputed {status})"
    except Exception:
        return str(base), time.time() - t0, "ERROR " + traceback.format_exc()
