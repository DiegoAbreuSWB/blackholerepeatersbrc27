"""Calibrate the alarm thresholds of every view on clean hours (docs/sbrc/02_protocol.md, "Calibração").

    python scripts/sbrc/calibrate.py ROOT [ROOT ...] --out results/sbrc/<id>/thresholds.json [--fa-per-h 1.0]

Clean hours: every decision instant of the monitor-mode ``none`` scenarios under the given roots (the calibration
seeds; never a test seed). Groups: :func:`qra.control.campaign.threshold_key` without the view (topology family, NV
failure level, exposure arm); the views share the per-stream statistics and differ only by which streams they fuse.

Rule (fixed before the test is opened). For an alarm budget B = floor(fa_per_h x H) rising edges in H clean hours:
for k = 0, 1, 2, ... let tau_e(k) be the smallest threshold of stream e whose own rising-edge count is <= k for that
threshold and every larger one; the view's thresholds are tau(k*) with k* the largest k whose *union* alarm (any
stream of the view at or above its threshold) has <= B rising edges. Equal per-stream k spreads the budget evenly
over the streams; the union count enforces the global budget (multiplicity over streams; the maximum over
candidates inside each stream already covers sources, routes and hypotheses).

Output: ``{group|view: {stream: tau}}`` plus ``_meta`` (clean hours, budget, k*, union alarms per group/view).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from qra.control import campaign as cp  # noqa: E402
from qra.control.policy import VIEWS  # noqa: E402

EPS = 1e-6


def rising(a: np.ndarray) -> int:
    a = np.asarray(a, bool)
    return int(a[0]) + int((a[1:] & ~a[:-1]).sum()) if len(a) else 0


def clean_runs(roots) -> dict:
    """{group: [epochs DataFrame, ...]} of the monitor ``none`` scenarios."""
    out: dict = {}
    for root in roots:
        for d in sorted(Path(root).glob("scenario=*")):
            m = d / "scenario.json"
            if not m.exists():
                continue
            sc = json.loads(m.read_text(encoding="utf-8"))["scenario"]
            if sc["attack"]["condition"] != "none" or sc["control"]["mode"] != "monitor":
                continue
            group = cp.threshold_key(dict(sc, control=dict(sc["control"], view="*"))).rsplit("|", 1)[0]
            out.setdefault(group, []).append(pd.read_parquet(d / "epochs.parquet"))
    return out


def stream_threshold(series: list[np.ndarray], k: int) -> float:
    """Smallest tau with <= k rising edges for tau and every larger candidate (candidates: observed values)."""
    allv = np.concatenate(series)
    # a budget of a few alarms per hour sits far in the upper tail: candidates above the 80th percentile
    vals = np.unique(allv[allv >= np.quantile(allv, 0.8)]) if len(allv) else allv
    cand = np.append(vals, vals.max() + EPS) if len(vals) else np.array([EPS])
    counts = np.array([sum(rising(s >= c) for s in series) for c in cand])
    ok = counts <= k
    # monotone: the first index from which every larger candidate is ok
    bad = np.flatnonzero(~ok)
    i = bad[-1] + 1 if len(bad) else 0
    return float(cand[min(i, len(cand) - 1)])


def calibrate_group(runs: list[pd.DataFrame], fa_per_h: float) -> tuple[dict, dict]:
    hours = sum(len(r) for r in runs) / 3600.0
    budget = int(np.floor(fa_per_h * hours))
    out, meta = {}, {}
    for view, streams in VIEWS.items():
        ser = {s: [r[f"stat_{s}"].to_numpy(float) for r in runs] for s in streams}
        best = None
        for k in range(0, budget + 1):
            tau = {s: stream_threshold(ser[s], k) for s in streams}
            union = sum(rising(np.any([r[f"stat_{s}"].to_numpy(float) >= tau[s] for s in streams], axis=0))
                        for r in runs)
            if union <= budget:
                best = (k, tau, union)
            else:
                break
        k, tau, union = best
        out[view] = tau
        meta[view] = dict(clean_h=hours, n_runs=len(runs), budget=budget, k=k, union_alarms=union,
                          fa_per_h=union / hours if hours else None)
    return out, meta


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fa-per-h", type=float, default=1.0)
    args = ap.parse_args()
    groups = clean_runs(args.roots)
    result, meta = {}, {}
    for g, runs in sorted(groups.items()):
        tau, m = calibrate_group(runs, args.fa_per_h)
        for view, t in tau.items():
            result[f"{g}|{view}"] = t
            meta[f"{g}|{view}"] = m[view]
    result["_meta"] = dict(fa_per_h=args.fa_per_h, roots=[str(r) for r in args.roots], groups=meta)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(result, indent=1, sort_keys=True), encoding="utf-8")
    for k, m in meta.items():
        print(k, {s: round(v, 2) for s, v in result[k].items()}, m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
