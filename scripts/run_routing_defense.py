"""Phase 7.5 — routing that avoids *observably* suspicious repeaters (level A-swap).

Phase 1 (100 requests): every swap outcome a repeater reports is logged with the request's source
(observable control-plane telemetry). Nodes whose reported failure ratio for some source exceeds the
calibrated natural failure probability (1 - p) are flagged (one-sided binomial, Bonferroni).
Phase 2 (100 new requests): routes avoid flagged nodes when an alternative path exists (shortest path in
the graph without flagged nodes; fallback to the plain route). Compared with plain hop routing on the same
scenarios and the same random stream. Ground truth is used only for scoring (precision / recall).

Usage: python scripts/run_routing_defense.py [--seeds 200]
"""
from __future__ import annotations

import argparse
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import networkx as nx  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

from qra.experiments.level_a import sample_pairs_original  # noqa: E402
from qra.experiments.replication import SERIES, make_scenario, series_name  # noqa: E402
from qra.routing.hops import HopRouting  # noqa: E402

P, INT, BUDGET = 0.8, 0.5, 2


def serve(route, src, att, targets, rng, log=None):
    """One request with A-swap semantics; optionally log reported swap outcomes (node, src, ok)."""
    if route is None:
        return 0
    fails = 0
    for v in route[1:-1]:
        elig = v in att and targets.get(v) == src
        while True:
            natural = rng.random() < P
            sab = elig and natural and rng.random() < INT
            ok = natural and not sab
            if log is not None:
                log.append((v, src, ok))
            if ok:
                break
            fails += 1
            if fails >= BUDGET:
                return 0
    return 1


def flag_nodes(log, alpha=0.01, min_n=3):
    df = pd.DataFrame(log, columns=["node", "src", "ok"])
    g = df.groupby(["node", "src"]).ok.agg(["size", "sum"])
    g = g[g["size"] >= min_n]
    m = max(1, len(g))
    flagged = set()
    for (node, src), r in g.iterrows():
        if stats.binomtest(int(r["size"] - r["sum"]), int(r["size"]), 1 - P, alternative="greater").pvalue < alpha / m:
            flagged.add(node)
    return flagged


def run(scn, seed, horizon=100):
    G = scn.graph
    att = set(scn.attackers)
    hop = HopRouting(G)
    rng = np.random.default_rng(seed)
    log = []
    pairs1 = scn.pairs if horizon == len(scn.pairs) else sample_pairs_original(
        G, scn.attackers, horizon, np.random.default_rng(seed + 5))
    for a, b in pairs1:                           # phase 1: monitoring under attack
        serve(hop.route(a, b), a, att, scn.targets, rng, log)
    flagged = flag_nodes(log)
    pairs2 = sample_pairs_original(G, scn.attackers, 100, np.random.default_rng(seed + 99))
    Gf = G.subgraph([v for v in G if v not in flagged]).copy()
    avoid = HopRouting(Gf)
    res = {}
    for mode in ("plain", "avoid", "no_attack"):
        r = np.random.default_rng(seed + 7)
        ok = []
        for a, b in pairs2:
            rt = hop.route(a, b)
            if mode == "avoid" and a in Gf and b in Gf:
                alt = avoid.route(a, b)
                rt = alt if alt is not None else rt
            ok.append(serve(rt, a, att if mode != "no_attack" else set(), scn.targets, r))
        res[mode] = 100 * np.mean(ok)
    tp = len(flagged & att)
    return dict(T_plain=res["plain"], T_avoid=res["avoid"], T_noattack=res["no_attack"], flagged=len(flagged),
                tp=tp, fp=len(flagged - att), fn=len(att - flagged))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=200)
    ap.add_argument("--n", type=int, default=48)
    ap.add_argument("--horizons", nargs="+", type=int, default=[100, 1000, 5000])
    args = ap.parse_args()
    rows = []
    for h in args.horizons:
        for topo, param in SERIES:
            for s in range(args.seeds if h <= 1000 else max(20, args.seeds // 4)):
                scn = make_scenario(topo, param, args.n, s)
                rows.append(dict(horizon=h, series=series_name(topo, param), seed=s,
                                 **run(scn, scn.event_seed % 2**31, h)))
    df = pd.DataFrame(rows)
    out = ROOT / "results" / "processed"
    df.to_csv(out / "routing_defense_runs.csv", index=False)
    from qra.metrics.provenance import campaign_manifest_path, write_manifest
    write_manifest(campaign_manifest_path(out, "routing_defense"), {"args": vars(args), "rows": len(df)})
    df["series"] = df.horizon.astype(str) + ":" + df.series
    g = df.groupby("series")
    summ = pd.DataFrame({
        "T_noattack": g.T_noattack.mean(), "T_plain": g.T_plain.mean(), "T_avoid": g.T_avoid.mean(),
        "gain_avoid_vs_plain": (df.T_avoid - df.T_plain).groupby(df.series).mean(),
        "gain_ci95": (df.T_avoid - df.T_plain).groupby(df.series).apply(
            lambda x: 1.96 * x.std(ddof=1) / np.sqrt(len(x))),
        "precision": g.tp.sum() / (g.tp.sum() + g.fp.sum()).replace(0, np.nan),
        "recall": g.tp.sum() / (g.tp.sum() + g.fn.sum()),
        "flagged_mean": g.flagged.mean()}).round(3)
    summ.to_csv(out / "routing_defense_summary.csv")
    print(summ.to_string())


if __name__ == "__main__":
    main()
