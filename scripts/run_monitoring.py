"""Phase 8 — monitoring / QST experiment (run + analysis).

Run:      python scripts/run_monitoring.py run [--workers 6] [--seeds 10]
Analyse:  python scripts/run_monitoring.py analyze

Detectors only use observables (see src/qra/monitoring/detectors.py). Scoring uses ground truth.
Windows per run (K requests per epoch): reference = clean[0, K/2); clean monitor = clean[K/2, K)
(false alarms); attack monitor = attack[0, K/2) (detections). Time to detection grows the attack
window in steps of 25 requests.
"""
from __future__ import annotations

import argparse
import sys
import time
import warnings
import zlib
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from qra.monitoring.detectors import (agg_alarm, node_alarm, prf, qst_alarm, qst_src_alarm,  # noqa: E402
                                      sample_tomography, src_alarm)
from qra.monitoring.experiment import VARIANTS, run_monitoring_task  # noqa: E402
from qra.metrics.provenance import campaign_manifest_path, write_manifest  # noqa: E402

TOPOS = [("grid", 0, 24), ("ba", 3, 48), ("er", 0.3, 48)]
K = 300
P_SWAP = 0.8


def cmd_run(args):
    """Independent shard processes (concurrent.futures pools deadlocked on this Windows setup)."""
    import subprocess
    tasks = [(v, t, p, n, s, K, "configs/ideal.yaml", {"swap_success_prob": P_SWAP})
             for v in VARIANTS for (t, p, n) in TOPOS for s in range(args.seeds)]
    logdir = ROOT / "results" / "raw" / "monitoring"
    logdir.mkdir(parents=True, exist_ok=True)
    if args.shard is None:
        write_manifest(campaign_manifest_path(logdir, "run_monitoring"),
                       {"n_tasks": len(tasks), "seeds": args.seeds, "workers": args.workers})
        procs = [subprocess.Popen([sys.executable, __file__, "run", "--workers", str(args.workers), "--seeds",
                                   str(args.seeds), "--shard", str(k)],
                                  stdout=open(logdir / f"shard{k}.out", "w"), stderr=subprocess.STDOUT)
                 for k in range(args.workers)]
        (logdir / "shard_pids.txt").write_text(" ".join(str(p.pid) for p in procs), encoding="utf-8")
        for p in procs:
            p.wait()
        return
    mine = tasks[args.shard::args.workers]
    with open(logdir / f"batch_shard{args.shard}.log", "a", encoding="utf-8") as fh:
        for i, t in enumerate(mine):
            path, dt, status = run_monitoring_task(t)
            fh.write(f"{time.strftime('%H:%M:%S')} {i + 1}/{len(mine)} {dt:6.1f}s {status[:1500]} {path}" + chr(10))
            fh.flush()


def node_src_alarm(sw, req, p_fail, alpha=0.01, min_swaps=3):
    """Per (repeater, request initiator) reported failure ratio (conditioned telemetry)."""
    from scipy import stats
    s = sw.merge(req[["rid", "src"]], left_on="request_id", right_on="rid", how="inner")
    g = s.groupby(["node", "src"]).reported_success.agg(["size", "sum"])
    g = g[g["size"] >= min_swaps]
    m = max(1, len(g))
    flagged = set()
    for (node, src), row in g.iterrows():
        fails = int(row["size"] - row["sum"])
        if stats.binomtest(fails, int(row["size"]), p_fail, alternative="greater").pvalue < alpha / m:
            flagged.add(node)
    return dict(flagged_nodes=sorted(flagged), alarm=bool(flagged))


def evaluate(req, sw, truth, rng, q=0.25):
    half = K // 2
    ref = req[(req.rid < half)]
    clean = req[(req.rid >= half) & (req.rid < K)]
    att_all = req[req.rid >= K]
    universe = set(sw.node.unique()) | set(truth.attacker)
    attackers = set(truth.attacker)
    out = []

    def tomo(df):
        d = df[df.success == 1]
        d = d.sample(frac=q, random_state=int(rng.integers(2**31))) if len(d) else d
        return sample_tomography(d, rng) if len(d) else pd.DataFrame(columns=["rid", "basis", "parity"])

    ref_tomo = tomo(ref)
    ref_sw = sw[sw.request_id.isin(ref.rid)]
    for label, mon in (("clean", clean), ("attack", att_all[att_all.rid < K + half])):
        mon_sw = sw[sw.request_id.isin(mon.rid)]
        r = {"window": label}
        mon_tomo = tomo(mon)
        r["QST"] = qst_alarm(ref_tomo, mon_tomo)["alarm"]
        r["QST_SRC"] = qst_src_alarm(ref_tomo, mon_tomo, mon.set_index("rid").src)["alarm"]
        r["AGG"] = agg_alarm(ref.success.values, mon.success.values)["alarm"]
        r["SRC"] = src_alarm(ref, mon)["alarm"]
        na = node_alarm(mon_sw, 1 - P_SWAP)
        r["NODE"] = na["alarm"]
        ns = node_src_alarm(mon_sw, mon, 1 - P_SWAP)
        r["NODE_SRC"] = ns["alarm"]
        for det, flagged in (("NODE", set(na["flagged_nodes"])), ("NODE_SRC", set(ns["flagged_nodes"]))):
            m = prf(flagged, attackers if label == "attack" else set(), universe)
            r[f"{det}_precision"], r[f"{det}_recall"], r[f"{det}_fp"] = m["precision"], m["recall"], m["fp"]
        r["F_delivered_mean"] = mon[mon.success == 1].del_F_phi_plus.mean()
        r["T_mon"] = mon.success.mean()
        r["T_ref"] = ref.success.mean()
        out.append(r)
    # time to detection (requests into the attack epoch)
    ttd = {}
    for det in ("QST", "QST_SRC", "AGG", "SRC", "NODE", "NODE_SRC"):
        ttd[det] = np.nan
        for w in range(25, K + 1, 25):
            mon = att_all[att_all.rid < K + w]
            mon_sw = sw[sw.request_id.isin(mon.rid)]
            if det == "QST":
                a = qst_alarm(ref_tomo, tomo(mon))["alarm"]
            elif det == "QST_SRC":
                a = qst_src_alarm(ref_tomo, tomo(mon), mon.set_index("rid").src)["alarm"]
            elif det == "AGG":
                a = agg_alarm(ref.success.values, mon.success.values)["alarm"]
            elif det == "SRC":
                a = src_alarm(ref, mon)["alarm"]
            elif det == "NODE":
                a = node_alarm(mon_sw, 1 - P_SWAP)["alarm"]
            else:
                a = node_src_alarm(mon_sw, mon, 1 - P_SWAP)["alarm"]
            if a:
                ttd[det] = w
                break
    # same sequential procedure on clean traffic (reference = first half, monitor grows over second half)
    clean_all = req[(req.rid >= half) & (req.rid < K)]
    fa = {}
    for det in ("QST", "QST_SRC", "AGG", "SRC", "NODE", "NODE_SRC"):
        fa[det] = 0
        for w in range(25, half + 1, 25):
            mon = clean_all[clean_all.rid < half + w]
            mon_sw = sw[sw.request_id.isin(mon.rid)]
            if det == "QST":
                a = qst_alarm(ref_tomo, tomo(mon))["alarm"]
            elif det == "QST_SRC":
                a = qst_src_alarm(ref_tomo, tomo(mon), mon.set_index("rid").src)["alarm"]
            elif det == "AGG":
                a = agg_alarm(ref.success.values, mon.success.values)["alarm"]
            elif det == "SRC":
                a = src_alarm(ref, mon)["alarm"]
            elif det == "NODE":
                a = node_alarm(mon_sw, 1 - P_SWAP)["alarm"]
            else:
                a = node_src_alarm(mon_sw, mon, 1 - P_SWAP)["alarm"]
            if a:
                fa[det] = 1
                break
    ttd.update({f"fa_{k}": v for k, v in fa.items()})
    return out, ttd


def cmd_analyze(args):
    rows, ttds = [], []
    base = ROOT / "results" / "raw" / "monitoring"
    for v in VARIANTS:
        for f in sorted((base / v).glob("*_requests.csv.gz")):
            stem = str(f)[: -len("_requests.csv.gz")]
            req = pd.read_csv(f)
            sw = pd.read_csv(stem + "_swaps.csv.gz")
            truth = pd.read_csv(stem + "_truth.csv")
            series = Path(stem).name.split("_n")[0]
            rng = np.random.default_rng(zlib.crc32(Path(stem).name.encode()))  # stable across processes
            res, ttd = evaluate(req, sw, truth, rng)
            for r in res:
                rows.append(dict(variant=v, series=series, run=Path(stem).name, **r))
            ttds.append(dict(variant=v, series=series, run=Path(stem).name, **{f"ttd_{k}": x for k, x in ttd.items()}))
    df = pd.DataFrame(rows)
    td = pd.DataFrame(ttds)
    proc = ROOT / "results" / "processed"
    df.to_csv(proc / "monitoring_windows.csv", index=False)
    td.to_csv(proc / "monitoring_ttd.csv", index=False)
    dets = ["QST", "QST_SRC", "AGG", "SRC", "NODE", "NODE_SRC"]
    summ = df.groupby(["variant", "window"])[dets + ["T_mon", "T_ref", "F_delivered_mean"]].mean().round(3)
    attr = df[df.window == "attack"].groupby("variant")[
        ["NODE_precision", "NODE_recall", "NODE_SRC_precision", "NODE_SRC_recall"]].mean().round(3)
    ttdm = td.groupby("variant")[[f"ttd_{d}" for d in dets]].agg(lambda s: s.mean()).round(1)
    det_p = td.groupby("variant")[[f"ttd_{d}" for d in dets]].agg(lambda s: s.notna().mean()).round(3)
    det_p.columns = [c.replace("ttd_", "P_detect300_") for c in det_p.columns]
    fa_p = td.groupby("variant")[[f"ttd_fa_{d}" for d in dets]].mean().round(3)
    fa_p.columns = [c.replace("ttd_fa_", "P_falsealarm150_") for c in fa_p.columns]
    seq = pd.concat([det_p, fa_p], axis=1)
    seq.to_csv(proc / "monitoring_sequential.csv")
    with pd.option_context("display.width", 250):
        print(seq.to_string())
    summ.to_csv(proc / "monitoring_summary.csv")
    attr.to_csv(proc / "monitoring_attribution.csv")
    ttdm.to_csv(proc / "monitoring_ttd_summary.csv")
    with pd.option_context("display.width", 200):
        print(summ.to_string())
        print(attr.to_string())
        print(ttdm.to_string())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "analyze"])
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--shard", type=int, default=None)
    args = ap.parse_args()
    cmd_run(args) if args.cmd == "run" else cmd_analyze(args)


if __name__ == "__main__":
    main()
