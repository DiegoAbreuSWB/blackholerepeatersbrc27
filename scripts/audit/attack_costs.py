"""Audit A5/A6: recompute the reported attack costs on eligible requests (B_crn, C) from raw records.

Claims checked (docs/replication_report.md §3): B_crn success 76.6 -> 46.4 %, wasted pairs 2.84 -> 4.30;
C success 100 -> 71.5 %, wasted 1.09 -> 3.56, latency 78.5 -> 86.2 ms; C useful deliveries (F >= 0.5) ~60 %.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
rows = []
for level in ("B_crn", "C"):
    df = pd.concat([pd.read_csv(f, usecols=["epoch", "eligible", "success", "pairs_wasted", "latency_ps",
                                            "above_threshold", "del_F_phi_plus", "outcome", "series"])
                    for f in sorted((ROOT / "results/raw/replication" / level).glob("*.csv.gz"))], ignore_index=True)
    for ep in ("baseline", "attack"):
        e = df[(df.epoch == ep) & (df.eligible == 1)]
        a = df[df.epoch == ep]
        rows.append(dict(level=level, epoch=ep, n_elig=len(e), success_elig=100 * e.success.mean(),
                         wasted_elig=e.pairs_wasted.mean(), latency_ms_elig_success=e[e.success == 1].latency_ps.mean() / 1e9,
                         useful_share_of_deliveries_all=(a[a.success == 1].above_threshold == 1).mean(),
                         useful_share_grid=(a[(a.success == 1) & (a.series == "grid")].above_threshold == 1).mean(),
                         F_delivered_mean=a[a.success == 1].del_F_phi_plus.mean()))
out = pd.DataFrame(rows)
out.to_csv(ROOT / "results/audit/attack/attack_costs_recomputed.csv", index=False)
print(out.round(3).to_string())
