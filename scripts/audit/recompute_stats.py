"""Audit A6: recompute the replication statistics directly from the raw per-request files.

Independent of scripts/analyze_replication.py (nothing is imported from it). Writes results/audit/stats/.

Estimands (unit of replication = scenario = (series, n, seed); a scenario fixes graph, attackers, targets, requests):
  T  = 100 * successes / requests (per scenario and epoch);  Ts = T_baseline - T_attack  (percentage points)
  pooled Ts: mean over scenarios; CIs: (i) t over scenarios, (ii) stratified by design point (series, n),
             (iii) cluster bootstrap over seeds (a seed index is shared by all points of a level)
  eligible-conditional effect: ratio estimator sum(success_b - success_a | eligible) / #eligible  (+ bootstrap CI)
             and the mean of per-scenario conditional differences (scenarios with >= 1 eligible request)
  request-level discordance: n10 = success in baseline and failure under attack; n01 = the reverse
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "results" / "raw" / "replication"
OUT = ROOT / "results" / "audit" / "stats"
LEVELS = ["A_orig", "A_swap", "B", "B_crn", "C"]
# follow-up arms run only on the matched C subset (audit P1): included in sections 3-4 when their raw data exist
OPTIONAL_LEVELS = [lv for lv in ("B_crn_p1", "C_v2") if any((RAW / lv).glob("*.csv.gz"))]
COLS = ["rid", "epoch", "success", "eligible", "series", "n", "seed", "outcome"]
EXTRA = ["above_threshold", "triggered", "del_F_phi_plus", "pairs_wasted", "latency_ps", "eg_success"]

# Claims transcribed from docs/replication_report.md (table, lines 14-18), to be checked, not trusted.
CLAIMS = {
    "A_orig": dict(n=11200, Tp=60.65, Ta=60.37, Ts=0.274, lo=0.236, hi=0.313, sd=2.08, neg=0.09, elig=17.2),
    "A_swap": dict(n=11200, Tp=88.89, Ta=88.63, Ts=0.263, lo=0.247, hi=0.279, sd=0.87, neg=0.04, elig=29.9),
    "B": dict(n=1680, Tp=87.15, Ta=86.93, Ts=0.214, lo=0.025, hi=0.404, sd=3.97, neg=0.41, elig=31.0),
    "B_crn": dict(n=1680, Tp=87.17, Ta=86.90, Ts=0.277, lo=0.244, hi=0.309, sd=0.68, neg=0.00, elig=30.2),
    "C": dict(n=240, Tp=99.80, Ta=99.47, Ts=0.338, lo=0.248, hi=0.427, sd=0.71, neg=0.00, elig=28.5),
}


def load_level(level: str) -> pd.DataFrame:
    frames = []
    for f in sorted((RAW / level).glob("*.csv.gz")):
        head = pd.read_csv(f, nrows=0).columns
        use = [c for c in COLS + EXTRA if c in head]
        frames.append(pd.read_csv(f, usecols=use))
    df = pd.concat(frames, ignore_index=True)
    df["level"] = level
    return df


def t_ci(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    m = x.mean()
    h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return m, m - h, m + h


def strat_ci(sc: pd.DataFrame, col="Ts"):
    """Stratified (design-point) CI: points are fixed effects, seeds are the random replicates."""
    g = sc.groupby(["series", "n"])[col]
    means, var, cnt = g.mean(), g.var(ddof=1), g.count()
    P = len(means)
    m = means.mean()
    se = np.sqrt((var / cnt).sum()) / P
    return m, m - 1.96 * se, m + 1.96 * se


def boot_ci(sc: pd.DataFrame, num_col: str, den_col: str | None = None, n_boot=4000, seed=12345):
    """Cluster bootstrap over seed indices (all design points sharing a seed index are resampled together).

    Vectorized: statistic = sum(num) / sum(den) over the resampled seeds (den = scenario count if None).
    """
    rng = np.random.default_rng(seed)
    g = sc.groupby("seed")
    num = g[num_col].sum().to_numpy(float)
    den = (g[den_col].sum() if den_col else g.size()).to_numpy(float)
    k = len(num)
    W = rng.multinomial(k, np.full(k, 1 / k), size=n_boot)
    return np.percentile((W @ num) / (W @ den), [2.5, 97.5])


def scenario_table(df: pd.DataFrame) -> pd.DataFrame:
    key = ["level", "series", "n", "seed"]
    b = df[df.epoch == "baseline"].set_index(key + ["rid"]).sort_index()
    a = df[df.epoch == "attack"].set_index(key + ["rid"]).sort_index()
    assert b.index.equals(a.index), "baseline and attack epochs do not have the same requests"
    assert (b.eligible.to_numpy() == a.eligible.to_numpy()).all()
    r = pd.DataFrame({"sb": b.success.to_numpy(), "sa": a.success.to_numpy(), "el": b.eligible.to_numpy()},
                     index=b.index).reset_index()
    if "above_threshold" in df:
        r["ub"] = b.above_threshold.fillna(0).to_numpy()
        r["ua"] = a.above_threshold.fillna(0).to_numpy()
    if "triggered" in df:
        r["trig_a"] = a.triggered.fillna(0).to_numpy()
        r["trig_b"] = b.triggered.fillna(0).to_numpy()
    r["n10"] = ((r.sb == 1) & (r.sa == 0)).astype(int)
    r["n01"] = ((r.sb == 0) & (r.sa == 1)).astype(int)
    agg = dict(n_req=("sb", "size"), Sb=("sb", "sum"), Sa=("sa", "sum"), n_elig=("el", "sum"),
               n10=("n10", "sum"), n01=("n01", "sum"))
    sc = r.groupby(key).agg(**agg)
    e = r[r.el == 1].groupby(key).agg(Sb_e=("sb", "sum"), Sa_e=("sa", "sum"), n10_e=("n10", "sum"),
                                      n01_e=("n01", "sum"))
    ne = r[r.el == 0].groupby(key).agg(Sb_ne=("sb", "sum"), Sa_ne=("sa", "sum"), n_ne=("sb", "size"),
                                       n10_ne=("n10", "sum"), n01_ne=("n01", "sum"))
    sc = sc.join(e).join(ne).fillna({"Sb_e": 0, "Sa_e": 0, "n10_e": 0, "n01_e": 0})
    if "ub" in r:
        sc = sc.join(r.groupby(key).agg(Ub=("ub", "sum"), Ua=("ua", "sum")))
    if "trig_a" in r:
        sc = sc.join(r.groupby(key).agg(trig_a=("trig_a", "sum"), trig_b=("trig_b", "sum")))
    sc = sc.reset_index()
    sc["Tp"] = 100 * sc.Sb / sc.n_req
    sc["Ta"] = 100 * sc.Sa / sc.n_req
    sc["Ts"] = sc.Tp - sc.Ta
    sc["Ts_elig"] = np.where(sc.n_elig > 0, 100 * (sc.Sb_e - sc.Sa_e) / sc.n_elig.where(sc.n_elig > 0), np.nan)
    sc["Ts_nonelig"] = 100 * (sc.Sb_ne - sc.Sa_ne) / sc.n_ne
    if "Ub" in sc:
        sc["Us"] = 100 * (sc.Ub - sc.Ua) / sc.n_req
    return sc


def ratio_elig(sc):
    return 100 * (sc.Sb_e.sum() - sc.Sa_e.sum()) / sc.n_elig.sum()


def pooled_row(level, sc, boot=True):
    m, lo, hi = t_ci(sc.Ts)
    sm, slo, shi = strat_ci(sc)
    row = dict(level=level, scenarios=len(sc), seeds=sc.seed.nunique(), points=sc.groupby(["series", "n"]).ngroups,
               Tp=sc.Tp.mean(), Ta=sc.Ta.mean(), Ts=m, Ts_lo_t=lo, Ts_hi_t=hi, Ts_lo_strat=slo, Ts_hi_strat=shi,
               Ts_sd=sc.Ts.std(ddof=1), share_neg=(sc.Ts < 0).mean(), share_zero=(sc.Ts == 0).mean(),
               n_req_total=int(sc.n_req.sum()), n_elig_total=int(sc.n_elig.sum()),
               elig_share=sc.n_elig.sum() / sc.n_req.sum(), share_scen_no_elig=(sc.n_elig == 0).mean(),
               Ts_elig_ratio=ratio_elig(sc), Ts_elig_mean_scen=sc.Ts_elig.mean(),
               n10_elig=int(sc.n10_e.sum()), n01_elig=int(sc.n01_e.sum()),
               n10_nonelig=int(sc.n10_ne.sum()), n01_nonelig=int(sc.n01_ne.sum()),
               Ts_nonelig=sc.Ts_nonelig.mean(),
               scen_nonelig_discordant=((sc.n10_ne + sc.n01_ne) > 0).mean())
    if boot:
        sc = sc.assign(d_e=100 * (sc.Sb_e - sc.Sa_e))
        row["Ts_lo_boot"], row["Ts_hi_boot"] = boot_ci(sc, "Ts")
        row["Ts_elig_ratio_lo"], row["Ts_elig_ratio_hi"] = boot_ci(sc, "d_e", "n_elig")
    if "Us" in sc:
        row["Us"] = sc.Us.mean()
    if "trig_a" in sc:
        row["trig_attack_epoch"] = int(sc.trig_a.sum())
        row["trig_baseline_epoch"] = int(sc.trig_b.sum())
    return row


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    scs = {}
    import sys
    for lv in LEVELS + OPTIONAL_LEVELS:
        cache = OUT / f"scenarios_{lv}.csv"
        if "--cached" in sys.argv and cache.exists():
            scs[lv] = pd.read_csv(cache)
        else:
            scs[lv] = scenario_table(load_level(lv))
            scs[lv].to_csv(cache, index=False)
        print(lv, "scenarios", len(scs[lv]), flush=True)

    # 1) pooled, each level over its own design (what the report table does)
    rows = [pooled_row(lv, scs[lv]) for lv in LEVELS]
    pooled = pd.DataFrame(rows)
    pooled.to_csv(OUT / "pooled_own_design.csv", index=False)

    # 2) claims vs recomputation
    chk = []
    for r in rows:
        c = CLAIMS[r["level"]]
        for k, v in (("n", r["scenarios"]), ("Tp", r["Tp"]), ("Ta", r["Ta"]), ("Ts", r["Ts"]),
                     ("lo", r["Ts_lo_t"]), ("hi", r["Ts_hi_t"]), ("sd", r["Ts_sd"]), ("neg", r["share_neg"]),  # elig = ratio estimator ("ponderado")
                     ("elig", r["Ts_elig_ratio"])):
            tol = 0.5 if k == "n" else (0.006 if k in ("neg",) else 0.0051 if k in ("Ts", "lo", "hi") else 0.051)
            chk.append(dict(level=r["level"], quantity=k, claimed=c[k], recomputed=v,
                            match=abs(float(v) - float(c[k])) <= tol))
    claims = pd.DataFrame(chk)
    claims.to_csv(OUT / "claims_vs_recomputed.csv", index=False)

    # 3) matched subset: exactly the scenarios that level C simulated
    keyc = scs["C"][["series", "n", "seed"]]
    matched = []
    msc = {}
    for lv in LEVELS + OPTIONAL_LEVELS:
        m = scs[lv].merge(keyc, on=["series", "n", "seed"], how="inner")
        msc[lv] = m
        matched.append(pooled_row(lv, m))
    pd.DataFrame(matched).to_csv(OUT / "pooled_matched_C_subset.csv", index=False)

    # 4) paired differences between levels on common scenarios
    diffs = []
    pairs = [("C", "B_crn"), ("B_crn", "A_swap"), ("B_crn", "B"), ("A_swap", "A_orig"), ("C", "A_swap")]
    pairs += [p for p in (("B_crn_p1", "B_crn"), ("C_v2", "C"), ("C_v2", "B_crn_p1")) if set(p) <= set(scs)]
    for a_, b_ in pairs:
        for scope, src in (("own", scs), ("C_subset", msc)):
            j = src[a_].merge(src[b_], on=["series", "n", "seed"], suffixes=("_1", "_2"))
            if len(j) < 3:
                continue
            for col in ("Ts", "Tp"):
                d = j[f"{col}_1"] - j[f"{col}_2"]
                m, lo, hi = t_ci(d)
                diffs.append(dict(contrast=f"{a_} - {b_}", scope=scope, quantity=col, scenarios=len(j),
                                  mean=m, lo=lo, hi=hi))
    pd.DataFrame(diffs).to_csv(OUT / "paired_level_contrasts.csv", index=False)

    # 5) per-series pooled (topology-level inference)
    ser = []
    for lv in LEVELS:
        for s, g in scs[lv].groupby("series"):
            m, lo, hi = t_ci(g.Ts)
            ser.append(dict(level=lv, series=s, scenarios=len(g), Ts=m, lo=lo, hi=hi,
                            n_elig=int(g.n_elig.sum()), Ts_elig_ratio=ratio_elig(g) if g.n_elig.sum() else np.nan))
    pd.DataFrame(ser).to_csv(OUT / "pooled_by_series.csv", index=False)

    # 6) the paper's unpaired estimator, from raw (A_orig, seeds 0-99 baseline vs 100-199 attack)
    a = scs["A_orig"]
    un = []
    for (s, n), g in a.groupby(["series", "n"]):
        b = g[g.seed < 100].Tp
        t = g[(g.seed >= 100) & (g.seed < 200)].Ta
        d = b.mean() - t.mean()
        se = np.sqrt(b.var(ddof=1) / len(b) + t.var(ddof=1) / len(t))
        un.append(dict(series=s, n=n, Ts_unpaired=d, lo=d - 1.96 * se, hi=d + 1.96 * se))
    un = pd.DataFrame(un)
    un.to_csv(OUT / "unpaired_original_estimator.csv", index=False)

    # 7) power: per design point, minimal detectable mean Ts (paired t, alpha 0.05, power 0.8)
    pw = []
    for lv in LEVELS:
        for (s, n), g in scs[lv].groupby(["series", "n"]):
            sd, k = g.Ts.std(ddof=1), len(g)
            mde = (stats.t.ppf(0.975, k - 1) + stats.t.ppf(0.8, k - 1)) * sd / np.sqrt(k) if k > 1 else np.nan
            ci_excl0 = t_ci(g.Ts)[1] > 0 or t_ci(g.Ts)[2] < 0
            pw.append(dict(level=lv, series=s, n=n, seeds=k, Ts=g.Ts.mean(), sd=sd, mde80=mde,
                           ci_excludes_0=ci_excl0, n_elig=int(g.n_elig.sum())))
    pw = pd.DataFrame(pw)
    pw.to_csv(OUT / "power_by_point.csv", index=False)

    summary = {
        "unpaired_share_negative": float((un.Ts_unpaired < 0).mean()),
        "unpaired_share_ci_covers_0": float(((un.lo <= 0) & (un.hi >= 0)).mean()),
        "unpaired_range": [float(un.Ts_unpaired.min()), float(un.Ts_unpaired.max())],
        "points_ci_excludes_0": pw.groupby("level").ci_excludes_0.sum().to_dict(),
        "points": pw.groupby("level").size().to_dict(),
        "mde80_median": pw.groupby("level").mde80.median().to_dict(),
        "claims_mismatch": claims[~claims.match].to_dict("records"),
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, default=float), encoding="utf-8")
    with pd.option_context("display.width", 250, "display.max_columns", 60):
        print(pooled.round(4).T)
        print(pd.DataFrame(matched).round(4).T)
        print(pd.DataFrame(diffs).round(4))
        print(claims)
        print(json.dumps(summary, indent=1, default=float))


if __name__ == "__main__":
    main()
