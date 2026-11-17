"""Dry check of benchmark campaign configs: expansion, splits and everything drawn before the simulation.

For every scenario of every config: ``runner.build_run`` (graph, placement, target, traffic, routes, benign
probability; no simulation), graph connectivity, planned exposure of the episode (requests from the target with
the attacker as interior node, issued in [t_on, t_off)), split by seed rank. Prints one summary row per config and
writes ``--out`` (CSV). Exit code 1 if any scenario fails to build or a graph is disconnected.

Usage: python scripts/benchmark/dry_check.py configs/benchmark/final/*.yaml --out results/benchmark/final/dry_check.csv
"""
from __future__ import annotations

import argparse
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import networkx as nx  # noqa: E402
import pandas as pd  # noqa: E402

from qra.framework import runner, spec, topologies  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("configs", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows, bad = [], 0
    for cfg in a.configs:
        res = spec.expand_campaign(cfg)
        seeds = sorted({int(r["seed"]) for r in res})
        for r in res:
            row = dict(config=Path(cfg).stem, scenario_id=spec.scenario_id(r), seed=int(r["seed"]),
                       split=runner.assign_split(r, seeds), family=r["topology"]["family"],
                       condition=r["attack"]["condition"], routing=(r.get("routing") or {}).get("policy", "shortest"))
            try:
                st = runner.build_run(r)
                g = st["graph"]
                a_ = st["attackers"][0]
                tgt = st["targets"][a_]
                exp = sum(1 for i, ((s, _d), route) in enumerate(zip(st["pairs"], st["routes"]))
                          if st["t_on_ps"] <= st["issue_times"][i] < st["t_off_ps"] and s == tgt
                          and a_ in topologies.interior_nodes(route))
                row.update(ok=True, connected=nx.is_connected(g), attacker=a_, target=tgt, exposed_planned=exp,
                           episode_s=(st["t_off_ps"] - st["t_on_ps"]) / 1e12, benign_prob=st.get("benign_prob"))
                bad += int(not row["connected"])
            except Exception as e:      # noqa: BLE001 - report every failure
                row.update(ok=False, error=f"{type(e).__name__}: {e}")
                bad += 1
            rows.append(row)
    df = pd.DataFrame(rows)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(a.out, index=False)
    att = df[df.condition == "abort"]
    summ = att.groupby("config").agg(n_seeds=("seed", "nunique"), exposed_med=("exposed_planned", "median"),
                                     exposed_min=("exposed_planned", "min"), zero_exposure=("exposed_planned",
                                                                                           lambda x: int((x == 0).sum())),
                                     episode_s_med=("episode_s", "median"))
    pd.set_option("display.width", 200)
    print(df.groupby("config").agg(n=("scenario_id", "size"), ok=("ok", "sum"), connected=("connected", "sum")).join(summ))
    print(df.drop_duplicates(["config", "seed"]).groupby(["config", "split"]).size().unstack(fill_value=0))
    if bad:
        print(df[(~df.ok) | (df.connected == False)].head(20).to_string())   # noqa: E712
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
