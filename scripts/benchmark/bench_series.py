"""Benchmark pass 1: detector score series, window features and window labels for every scenario of a campaign.

For each scenario and each G3 budget level it builds a :class:`qra.benchmark.detectors.ScenarioEngine` on the
observable views only, computes the score series of every method at decision instants (step ``--step-s``, trailing
window ``--window-s``) and the window features; window labels and episode truth come from G0 and are stored in
separate columns/tables (used only for training labels and evaluation). Classical methods do not depend on the G3
budget and are stored once (budget -1).

Usage: python scripts/benchmark/bench_series.py <dataset root> --out <dir> [--workers 8] [--window-s 60 --step-s 5]
Independent shard processes (no pools: concurrent.futures deadlocks on this Windows host); finished shards are
kept, so a rerun only recomputes missing shard files (--force recomputes).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from qra.benchmark import data as D  # noqa: E402
from qra.benchmark.detectors import METHOD_VIEW, ScenarioEngine, window_features  # noqa: E402
from qra.metrics.provenance import campaign_manifest_path, write_manifest  # noqa: E402

CLASSICAL = [m for m, v in METHOD_VIEW.items() if v in ("endpoint", "ctrl_full")]
QUANTUM = [m for m, v in METHOD_VIEW.items() if v in ("quantum", "joint", "joint_full")]


def scenario_meta(root: Path, sid: str) -> dict:
    tr = D.load_truth(root, sid)
    side = json.loads((root / "_index" / f"scenario={sid}.json.manifest.json").read_text(encoding="utf-8"))
    s = side["spec"]
    hwp = s["hardware"]["params"]
    profile = hwp["name"] if hwp["name"] == "ideal" else f"{hwp['name']}_p{hwp['swap_success_prob']:g}"
    return dict(scenario_id=sid, campaign=s.get("campaign"), seed=int(s["seed"]), split=s["runner"]["split"],
                family=s["topology"]["family"], n_nodes=int(s["topology"]["n"]), profile=profile,
                p_swap=float(hwp["swap_success_prob"]), condition=tr.condition, kind=tr.kind,
                intensity=float(s["attack"]["intensity"]), target_share=s["traffic"].get("target_share"),
                target_dest=s["traffic"].get("target_dest", "uniform"),
                routing=(s.get("routing") or {}).get("policy", "shortest"), attacker_node=s["attack"].get("attacker_node"),
                node_uid=tr.node_uid, target_uid=tr.target_uid, t_on=tr.t_on, t_off=tr.t_off,
                t_first_opportunity=tr.t_first_opportunity, t_first_action=tr.t_first_action, n_actions=tr.n_actions,
                n_requests_exposed_planned=tr.factors["n_requests_exposed_planned"],
                other_uid=r1r2_other(root, sid, s["attack"].get("attacker_node")) if s["topology"]["family"] == "r1r2" else None,
                budgets=sorted(float(b) for b in s["observation"]["g3_budget"]),
                delay_ps=int(s["observation"]["collection_delay_ps"][0]), loss=float(s["observation"]["loss"][0]))


def r1r2_other(root: Path, sid: str, attacker) -> str | None:
    """Exported uid of the other ambiguity candidate (R1 <-> R2) of an r1r2 scenario (G0 node map; evaluation only)."""
    from qra.framework.topologies import R1R2_R1, R1R2_R2
    if attacker is None:
        return None
    nm = pd.read_parquet(root / "view=G0" / "table=g0_node_map" / f"scenario={sid}")
    other = R1R2_R2 if int(attacker) == R1R2_R1 else R1R2_R1
    row = nm[nm.graph_node.astype(str) == str(other)]
    return str(row.node_uid.iloc[0]) if len(row) else None


def action_times(root: Path, sid: str) -> np.ndarray:
    ev = pd.read_parquet(root / "view=G0" / "table=g0_events" / f"scenario={sid}",
                         columns=["t_ps", "kind", "g0_executed"])
    return np.sort(ev[(ev.kind == "SWAP") & ev.g0_executed.fillna(False).astype(bool)].t_ps.to_numpy(np.int64))


def process(root: Path, sid: str, window_ps: int, step_ps: int) -> tuple[list, list, dict, list]:
    meta = scenario_meta(root, sid)
    acts = action_times(root, sid)
    series, feats, budget_rows = [], [], []
    for i, b in enumerate(meta["budgets"]):
        obs = D.load_observations(root, sid, D.obs_id(meta["delay_ps"], meta["loss"], b))
        eng = ScenarioEngine(obs, window_ps, step_ps)
        methods = (CLASSICAL if i == 0 else []) + QUANTUM
        for m in methods:
            series.append(pd.DataFrame({"scenario_id": sid, "budget": -1.0 if m in CLASSICAL else b, "method": m,
                                        "k": np.arange(len(eng.times)), "t": eng.times, "score": eng.series(m)}))
        f = window_features(eng)
        lo = f.t.to_numpy() - window_ps
        n_act = np.searchsorted(acts, f.t.to_numpy(), side="right") - np.searchsorted(acts, lo, side="right")
        f = f.assign(scenario_id=sid, budget=b, label_exec=(n_act > 0).astype(np.int8), n_act_window=n_act,
                     rel_time=f.t / max(obs.t_end, 1))
        feats.append(f)
        meta["t_end"] = int(obs.t_end)
        # sampling cost of the observation policy: application pairs consumed by measurement at this budget
        budget_rows.append(dict(scenario_id=sid, budget=b, n_requests=len(obs.requests),
                                n_delivered=int((obs.requests.outcome == "SUCCESS").sum()),
                                n_rejected=int((obs.requests.outcome == "REJECTED").sum()),
                                n_fail_swap=int((obs.requests.outcome == "FAIL_SWAP").sum()),
                                n_timeout=int((obs.requests.outcome == "TIMEOUT").sum()),
                                n_measured=len(obs.parities), t_end=int(obs.t_end)))
    return series, feats, meta, budget_rows


def run_shard(root: Path, out: Path, sids: list[str], shard: int, window_ps: int, step_ps: int) -> None:
    S, F, M, B = [], [], [], []
    t0 = time.time()
    for j, sid in enumerate(sids):
        s, f, m, b = process(root, sid, window_ps, step_ps)
        S += s
        F += f
        M.append(m)
        B += b
        print(f"{time.strftime('%H:%M:%S')} shard {shard} {j + 1}/{len(sids)} {sid} {time.time() - t0:.0f}s", flush=True)
    for name, parts in (("series", S), ("features", F), ("budget", [pd.DataFrame(B)])):
        df = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
        tmp = out / name / f"shard{shard}.parquet.tmp"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        df.to_parquet(tmp, index=False)
        os.replace(tmp, out / name / f"shard{shard}.parquet")
    meta = pd.DataFrame(M)
    meta["budgets"] = meta["budgets"].map(json.dumps)
    tmp = out / "meta" / f"shard{shard}.parquet.tmp"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    meta.to_parquet(tmp, index=False)
    os.replace(tmp, out / "meta" / f"shard{shard}.parquet")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--window-s", type=float, default=60.0)
    ap.add_argument("--step-s", type=float, default=5.0)
    ap.add_argument("--shard", type=int, default=None)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    root, out = Path(a.root), Path(a.out)
    sids = D.list_scenarios(root)
    W, step = int(a.window_s * D.PS), int(a.step_s * D.PS)
    if a.shard is not None:
        run_shard(root, out, sids[a.shard::a.workers], a.shard, W, step)
        return 0
    out.mkdir(parents=True, exist_ok=True)
    write_manifest(campaign_manifest_path(out, "bench_series"),
                   {"root": str(root), "n_scenarios": len(sids), "window_s": a.window_s, "step_s": a.step_s,
                    "workers": a.workers})
    procs = []
    for k in range(a.workers):
        if not a.force and all((out / d / f"shard{k}.parquet").exists()
                               for d in ("series", "features", "meta", "budget")):
            continue
        log = open(out / f"shard{k}.log", "w", encoding="utf-8")
        procs.append((subprocess.Popen([sys.executable, __file__, str(root), "--out", str(out), "--workers",
                                        str(a.workers), "--window-s", str(a.window_s), "--step-s", str(a.step_s),
                                        "--shard", str(k)], stdout=log, stderr=subprocess.STDOUT), log))
    bad = []
    for k, (p, log) in enumerate(procs):
        p.wait()
        log.close()
        bad += [k] if p.returncode else []
    missing = [k for k in range(a.workers) if not (out / "meta" / f"shard{k}.parquet").exists()]
    print(f"{len(sids)} scenarios; shards failed {bad}; missing {missing}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
