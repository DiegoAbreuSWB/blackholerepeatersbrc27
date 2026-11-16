"""Audit finding E1: A_orig conditional effect with the model's own exposure definition.

`eligible` (analysis flag, replication.eligible_flags) uses the HopRouting route and only interior attackers.
`eligible_route` (written by level_a.simulate_orig in the attack arm) uses the original model's own route
(nx.shortest_path) and includes an attacking destination, which the original code also penalises.
Exposure here = eligible_route of the attack arm AND hops >= 2 (1-hop routes perform no swap).

Writes results/audit/stats/A_orig_eligibility_recomputed.{csv,json}.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "audit" / "stats"


def main():
    rows = []
    for f in sorted((ROOT / "results" / "raw" / "replication" / "A_orig").glob("*.csv.gz")):
        d = pd.read_csv(f, usecols=["rid", "epoch", "success", "eligible", "eligible_route", "hops", "series", "n", "seed"])
        b = d[d.epoch == "baseline"].set_index("rid").sort_index()
        a = d[d.epoch == "attack"].set_index("rid").sort_index()
        expo = (a.eligible_route == 1) & (a.hops.fillna(0) >= 2)
        rows.append(dict(series=a.series.iloc[0], n=int(a.n.iloc[0]), seed=int(a.seed.iloc[0]),
                         n_old=int(a.eligible.sum()), n_new=int(expo.sum()),
                         agree=int(((a.eligible == 1) == expo).sum()),
                         sb_old=int(b.success[a.eligible == 1].sum()), sa_old=int(a.success[a.eligible == 1].sum()),
                         sb_new=int(b.success[expo].sum()), sa_new=int(a.success[expo].sum()),
                         sb_ne=int(b.success[~expo].sum()), sa_ne=int(a.success[~expo].sum()), n_ne=int((~expo).sum())))
    sc = pd.DataFrame(rows)
    sc.to_csv(OUT / "A_orig_eligibility_recomputed.csv", index=False)

    rng = np.random.default_rng(12345)
    g = sc.groupby("seed")[["sb_old", "sa_old", "n_old", "sb_new", "sa_new", "n_new", "sb_ne", "sa_ne", "n_ne"]].sum()
    W = rng.multinomial(len(g), np.full(len(g), 1 / len(g)), size=4000)

    def ratio(num_b, num_a, den):
        est = 100 * (g[num_b].sum() - g[num_a].sum()) / g[den].sum()
        boot = 100 * (W @ (g[num_b] - g[num_a]).to_numpy()) / (W @ g[den].to_numpy())
        return float(est), [float(x) for x in np.percentile(boot, [2.5, 97.5])]

    out = {
        "requests_attack_arm": int(len(sc) * 100),
        "exposed_old_flag": int(sc.n_old.sum()), "exposed_model_flag": int(sc.n_new.sum()),
        "classification_agreement": float(sc.agree.sum() / (len(sc) * 100)),
        "conditional_effect_old_flag_pp": ratio("sb_old", "sa_old", "n_old"),
        "conditional_effect_model_flag_pp": ratio("sb_new", "sa_new", "n_new"),
        "non_exposed_effect_model_flag_pp": ratio("sb_ne", "sa_ne", "n_ne"),
    }
    (OUT / "A_orig_eligibility_recomputed.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
