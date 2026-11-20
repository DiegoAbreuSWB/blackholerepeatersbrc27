"""False alarms of the clean test runs counted like the calibration (audit 2026-11-20).

The calibration counts rising edges of the union alarm on the *raw* per-stream statistics (calibration runs have no
rule). In the test, the monitor arm replays the policy, which re-baselines after its own would-be rules. This script
recounts, for every clean monitor test run with a would-be rule, the union rising edges on the raw statistics
(``ref_from`` = None at every instant) with the frozen thresholds, and compares them with the replay count.

    python scripts/sbrc/audit_fa_raw.py --analysis audit/sbrc_fc84c99/analysis_v2 --out audit/sbrc_fc84c99/tables
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from qra.control import campaign as cp, detector  # noqa: E402
from qra.control.policy import VIEWS  # noqa: E402
import sbrc_lib as L  # noqa: E402

PS = L.PS


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    an = Path(args.analysis)
    ix = pd.read_pickle(an / "scenarios.pkl")
    lp = pd.read_pickle(an / "closed_loop.pkl")
    ve = pd.read_pickle(ROOT / "results/sbrc/final/analysis/views.pkl")
    c = ix[(ix.condition == "none") & (ix["mode"] == "monitor")].merge(lp[["sid", "n_rules"]], on="sid")
    rows = []
    for x in c[c.n_rules > 0].itertuples():
        d = Path(x.dir)
        sc = x.scenario
        graph = cp.build(sc)["graph"]
        store = detector.replay(graph, cp.load_received(d / "received.parquet"))
        ep = pd.read_parquet(d / "epochs.parquet")
        thr = {k: float(v) for k, v in sc["control"]["thresholds"].items()}
        on = []
        for t in ep.t_ps.to_numpy(np.int64):
            on.append(any(store.stat(s, int(t), 60 * PS, None) >= thr[s] for s in VIEWS["full"]))
        on = np.array(on, bool)
        raw = int(on[0]) + int((on[1:] & ~on[:-1]).sum())
        rep = ve[(ve.sid == x.sid) & (ve.view == "full")]
        rows.append(dict(sid=x.sid, exposure=x.exposure, p_fail=x.p_fail, seed=x.seed, would_be_rules=int(x.n_rules),
                         rises_replay_policy=int(rep.n_rises.iloc[0]) if len(rep) else np.nan, rises_raw_statistic=raw))
    df = pd.DataFrame(rows)
    out = Path(args.out)
    df.to_csv(out / "falsos_alarmes_estatistica_bruta.csv", index=False)
    print(df.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
