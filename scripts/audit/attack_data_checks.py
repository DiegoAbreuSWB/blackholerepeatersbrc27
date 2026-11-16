"""Audit A5: attack-integrity invariants checked on the stored per-request records (B, B_crn, C).

Writes results/audit/attack/data_invariants.csv and outcome_taxonomy.csv.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "audit" / "attack"
OUT.mkdir(parents=True, exist_ok=True)
COLS = ["rid", "epoch", "outcome", "eligible", "triggered", "eligible_swaps", "n_fail_malicious", "n_fail_natural",
        "swaps", "swaps_ok", "delivered", "success", "above_threshold", "hops", "approved", "eg_success", "pairs_wasted"]
rows, tax = [], []
for level in ("B", "B_crn", "C"):
    df = pd.concat([pd.read_csv(f, usecols=COLS) for f in sorted((ROOT / "results/raw/replication" / level).glob("*.csv.gz"))],
                   ignore_index=True)
    b, a = df[df.epoch == "baseline"], df[df.epoch == "attack"]
    rows.append(dict(
        level=level, requests=len(df),
        trig_in_baseline=int(b.triggered.fillna(0).gt(0).sum()),
        eligswaps_in_baseline=int(b.eligible_swaps.fillna(0).gt(0).sum()),
        malicious_fail_in_baseline=int(b.n_fail_malicious.fillna(0).gt(0).sum()),
        trig_on_static_noneligible=int(a[(a.eligible == 0)].triggered.fillna(0).gt(0).sum()),
        runtime_elig_on_static_noneligible=int(a[(a.eligible == 0)].eligible_swaps.fillna(0).gt(0).sum()),
        static_elig_requests_attack_epoch=int((a.eligible == 1).sum()),
        static_elig_with_runtime_elig=int(((a.eligible == 1) & a.eligible_swaps.fillna(0).gt(0)).sum()),
        static_elig_triggered=int(((a.eligible == 1) & a.triggered.fillna(0).gt(0)).sum()),
        malicious_fail_without_trigger=int((a.n_fail_malicious.fillna(0).gt(0) & a.triggered.fillna(0).eq(0)).sum()),
        success_without_delivery=int(((df.outcome == "SUCCESS") & (df.delivered.fillna(0) == 0)).sum()),
        delivery_without_success=int(((df.outcome != "SUCCESS") & (df.delivered.fillna(0) == 1)).sum()),
        useful_without_success=int(((df.outcome != "SUCCESS") & (df.above_threshold.fillna(0) == 1)).sum()),
        swaps_ok_gt_swaps=int((df.swaps_ok > df.swaps).sum()),
        success_flag_mismatch=int(((df.outcome == "SUCCESS").astype(int) != df.success).sum()),
    ))
    t = df.groupby(["epoch", "outcome"]).size().unstack(fill_value=0)
    t["level"] = level
    tax.append(t.reset_index())
pd.DataFrame(rows).to_csv(OUT / "data_invariants.csv", index=False)
pd.concat(tax).to_csv(OUT / "outcome_taxonomy.csv", index=False)
print(pd.DataFrame(rows).T.to_string())
print(pd.concat(tax).to_string())
