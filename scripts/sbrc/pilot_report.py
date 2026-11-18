"""Pilot report of the SBRC campaign: cost, exposure, clean-time statistics, topology diversity.

    python scripts/sbrc/pilot_report.py results/sbrc/pilot [--structural-seeds 2000-2039]

Writes ``<root>/report/``: ``runtime.csv``, ``exposure.csv``, ``clean_stats.csv`` (clean-time quantiles of each
stream's statistic per family x NV level), ``fa_curve.csv`` (rising-edge alarms per clean hour vs threshold),
``separation.csv`` (max statistic during the episode vs the clean maximum, per arm) and ``topology.csv``
(structural diversity of the candidate main topologies over seeds, no simulation).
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
from qra.framework import attacks, topologies  # noqa: E402
from qra.routing.hops import HopRouting  # noqa: E402

PS = 10**12
STREAMS = ("outcome", "report", "parity")


def scenarios(root: Path) -> pd.DataFrame:
    rows = []
    for d in sorted(root.glob("scenario=*")):
        m = d / "scenario.json"
        if not m.exists():
            continue
        meta = json.loads(m.read_text(encoding="utf-8"))
        sc = meta["scenario"]
        ep = json.loads((d / "episode.json").read_text(encoding="utf-8"))
        rows.append(dict(dir=str(d), sid=meta["scenario_id"], family=sc["topology"]["family"], p_fail=sc["p_fail"],
                         condition=sc["attack"]["condition"], target_mode=sc["attack"].get("target_mode", "source"),
                         intensity=sc["attack"].get("intensity", 1.0), seed=sc["seed"], mode=sc["control"]["mode"],
                         share=sc["traffic"]["target_share"], dest=sc["traffic"].get("target_dest", "uniform"),
                         wall_s=meta["wall_s"], **{k: ep[k] for k in ("attacker", "target", "t_on_ps", "t_off_ps",
                                                                       "t_first_action_ps", "n_actions",
                                                                       "n_opportunities", "n_requests_exposed_planned",
                                                                       "n_requests_in_episode", "matched_prob",
                                                                       "horizon_ps")}))
    return pd.DataFrame(rows)


def rising(a: np.ndarray) -> int:
    a = np.asarray(a, bool)
    return int(a[0]) + int((a[1:] & ~a[:-1]).sum()) if len(a) else 0


def clean_segments(sc: pd.DataFrame) -> list[tuple[pd.DataFrame, pd.Series]]:
    """Clean epochs: whole ``none`` runs (one per seed: the paired attack runs are identical before t_on)."""
    out = []
    for _, r in sc[sc.condition == "none"].iterrows():
        ep = pd.read_parquet(Path(r.dir) / "epochs.parquet")
        out.append((ep, r))
    return out


def fa_curve(segs, stream: str, grid: np.ndarray) -> pd.DataFrame:
    hours = sum(len(ep) for ep, _ in segs) / 3600.0
    rows = []
    for thr in grid:
        n = sum(rising(ep[f"stat_{stream}"].to_numpy() >= thr) for ep, _ in segs)
        rows.append(dict(stream=stream, threshold=float(thr), alarms=n, clean_h=hours, fa_per_h=n / hours if hours else np.nan))
    return pd.DataFrame(rows)


def structural(families, seeds) -> pd.DataFrame:
    """For each family x seed: attacker (relay placement) load, target exposure, alternatives avoiding the attacker."""
    import networkx as nx
    rows = []
    for fam, param in families:
        for seed in seeds:
            sc = dict(seed=seed)
            g = topologies.make_bench_graph(fam, 12, param, cp._seed(sc, "topology"))
            rng = np.random.default_rng(cp._seed(sc, "attack"))
            a = attacks.place_attackers(g, 1, "relay", rng)[0]
            t = attacks.choose_targets(g, [a], "source", rng, choice="relayed")[a]
            hop = HopRouting(g)
            pairs = [(s, d) for s in g for d in g if s != d]
            through = [(s, d) for s, d in pairs if a in hop.route(s, d)[1:-1]]
            tgt_dests = [d for d in g if d != t]
            tgt_through = [d for d in tgt_dests if a in hop.route(t, d)[1:-1]]
            sub = g.subgraph([v for v in g if v != a])
            alt, stretch = [], []
            for s, d in through:
                if nx.has_path(sub, s, d):
                    alt.append(1)
                    stretch.append(nx.shortest_path_length(sub, s, d) - nx.shortest_path_length(g, s, d))
                else:
                    alt.append(0)
            t_alt = [d for d in tgt_through if nx.has_path(sub, t, d)]
            rows.append(dict(family=fam, seed=seed, n_edges=g.number_of_edges(),
                             mean_hops=np.mean([len(hop.route(s, d)) - 1 for s, d in pairs]), attacker=a, target=t,
                             attacker_load=len(through) / len(pairs), target_frac_via=len(tgt_through) / len(tgt_dests),
                             frac_with_alternative=np.mean(alt) if alt else np.nan,
                             target_frac_with_alternative=len(t_alt) / len(tgt_through) if tgt_through else np.nan,
                             mean_stretch=np.mean(stretch) if stretch else np.nan,
                             articulation=int(a in set(nx.articulation_points(g)))))
    return pd.DataFrame(rows)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--structural-seeds", default="2000-2039")
    args = ap.parse_args()
    root = Path(args.root)
    out = root / "report"
    out.mkdir(parents=True, exist_ok=True)
    sc = scenarios(root)
    sc.groupby(["family", "p_fail"]).wall_s.describe()[["count", "mean", "50%", "max"]].to_csv(out / "runtime.csv")
    att = sc[sc.condition != "none"]
    att.groupby(["family", "condition", "target_mode"])[["n_requests_exposed_planned", "n_actions", "n_opportunities",
                                                         "matched_prob"]].median().to_csv(out / "exposure.csv")
    rows, curves, sep = [], [], []
    for (fam, pf), g in sc.groupby(["family", "p_fail"]):
        segs = clean_segments(g)
        if not segs:
            continue
        for s in STREAMS:
            vals = np.concatenate([ep[f"stat_{s}"].to_numpy() for ep, _ in segs])
            rows.append(dict(family=fam, p_fail=pf, stream=s, clean_s=len(vals), q50=np.quantile(vals, 0.5),
                             q99=np.quantile(vals, 0.99), max=vals.max()))
            grid = np.unique(np.round(np.quantile(vals, np.linspace(0.5, 1.0, 41)), 3))
            c = fa_curve(segs, s, np.append(grid, vals.max() + 1e-6))
            curves.append(c.assign(family=fam, p_fail=pf))
            cmax = vals.max()
            for _, r in g[g.condition != "none"].iterrows():
                ep = pd.read_parquet(Path(r.dir) / "epochs.parquet")
                lo = r.t_first_action_ps if pd.notna(r.t_first_action_ps) else r.t_on_ps
                w = ep[(ep.t_ps >= lo) & (ep.t_ps < r.t_off_ps + 60 * PS)]
                sep.append(dict(family=fam, p_fail=pf, stream=s, condition=r.condition, target_mode=r.target_mode,
                                seed=r.seed, n_actions=r.n_actions, ep_max=w[f"stat_{s}"].max() if len(w) else np.nan,
                                clean_max=cmax))
    pd.DataFrame(rows).to_csv(out / "clean_stats.csv", index=False)
    pd.concat(curves).to_csv(out / "fa_curve.csv", index=False)
    sp = pd.DataFrame(sep)
    sp["above_clean_max"] = sp.ep_max > sp.clean_max
    sp.to_csv(out / "separation.csv", index=False)
    lo, hi = (int(x) for x in args.structural_seeds.split("-"))
    structural([("grid", 0), ("ba", 2)], range(lo, hi + 1)).to_csv(out / "topology.csv", index=False)
    print((out / "runtime.csv").read_text())
    print(pd.read_csv(out / "exposure.csv").to_string())
    print(pd.DataFrame(rows).round(2).to_string())
    print(sp.groupby(["family", "p_fail", "condition", "target_mode", "stream"]).above_clean_max.mean().unstack().round(2)
          .to_string())
    topo = pd.read_csv(out / "topology.csv")
    print(topo.groupby("family")[["n_edges", "mean_hops", "attacker_load", "target_frac_via", "frac_with_alternative",
                                  "target_frac_with_alternative", "mean_stretch", "articulation"]].mean().round(3)
          .to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
