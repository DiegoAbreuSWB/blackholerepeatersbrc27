"""Generate the LaTeX tables of paper/main.tex from stored results (audit finding P4: hand-typed tables).

Inputs (all produced by other scripts; nothing is simulated here):
  results/audit/stats/pooled_own_design.csv        scripts/audit/recompute_stats.py
  results/audit/stats/pooled_matched_C_subset.csv  scripts/audit/recompute_stats.py
  results/audit/stats/A_orig_eligibility_recomputed.json  scripts/audit/recompute_A_orig_eligibility.py
  results/raw/replication/<level>/*.csv.gz          per-request records (cost table, quality metrics)
  results/processed/monitoring_ttd.csv              scripts/run_monitoring.py

Outputs: paper/tables/*.tex (included by main.tex with \\input) and results/processed/paper_numbers.json
(every number the tables print, for diffing across revisions).

Usage: python scripts/make_paper_tables.py [--check]   (--check: fail if a regenerated table differs from disk)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
STATS = ROOT / "results" / "audit" / "stats"
RAW = ROOT / "results" / "raw" / "replication"
PROC = ROOT / "results" / "processed"
OUT = ROOT / "paper" / "tables"

LEVEL_LABEL = {
    "A_orig": "A-orig (original code)",
    "A_swap": "A-swap (0.8 per swap)",
    "B": "B (SeQUeNCe ideal, weakly paired)",
    "B_crn": "B-crn (SeQUeNCe ideal, CRN)",
    "B_crn_p1": "B-crn, $p_\\mathrm{swap}=1$ (CRN; subset)",
    "C": "C (SeQUeNCe NV, CRN; subset)",
    "C_v2": "C-v2 (NV-inspired phenomenological, CRN; subset)",
}
POOLED_ORDER = ["A_orig", "A_swap", "B", "B_crn", "C"]
MATCHED_ORDER = ["A_orig", "A_swap", "B", "B_crn", "B_crn_p1", "C", "C_v2"]
DETECTORS = [("QST", "QST, delivered pairs"), ("QST_SRC", "QST per source"), ("AGG", "Aggregate success"),
             ("SRC", "Success per source"), ("NODE", "Reported failures per node"),
             ("NODE_SRC", "Reported failures per node$\\times$source")]
VARIANTS = [("abort_i0.5", "abort 0.5"), ("abort_i1.0", "abort 1.0"), ("control_drop", "drop"),
            ("control_flip", "flip"), ("operation_success", "operation")]

numbers: dict = {}


def f(x, d=2):
    return f"{x:.{d}f}"


def pct(x):
    return f"{100 * x:.0f}\\%"


def ci(est, lo, hi, d=3):
    return f"${est:.{d}f}\\;[{lo:.{d}f},{hi:.{d}f}]$"


# ---------------------------------------------------------------------------------------------------------
def table_pooled() -> str:
    df = pd.read_csv(STATS / "pooled_own_design.csv").set_index("level")
    e1 = json.loads((STATS / "A_orig_eligibility_recomputed.json").read_text(encoding="utf-8"))
    rows = []
    for lv in POOLED_ORDER:
        r = df.loc[lv]
        elig = r.Ts_elig_ratio
        elig_s = f(elig, 1)
        if lv == "A_orig":
            elig = e1["conditional_effect_model_flag_pp"][0]
            elig_s = f"{elig:.1f}$^\\dagger$"
        numbers[f"pooled.{lv}"] = dict(scen=int(r.scenarios), Tp=r.Tp, Ta=r.Ta, Ts=r.Ts, lo=r.Ts_lo_t, hi=r.Ts_hi_t,
                                       sd=r.Ts_sd, neg=r.share_neg, elig=elig)
        rows.append(f"{LEVEL_LABEL[lv]} & {int(r.scenarios)} & {f(r.Tp)} & {f(r.Ta)} & {ci(r.Ts, r.Ts_lo_t, r.Ts_hi_t)}"
                    f" & {f(r.Ts_sd)} & {pct(r.share_neg)} & {elig_s}\\\\")
    return "\n".join([
        "\\begin{table}[t]", "\\centering\\small",
        "\\caption{Pooled paired effect of the targeted QBHA (intensity $0.4/0.8$). $T_s$ in p.p.\\ with 95\\% CI; "
        "SD is the per-scenario standard deviation; ``elig.'' is the effect on requests whose route crosses an attacker "
        "that targets their source (weighted by their number). $^\\dagger$For A-orig, exposure follows the original "
        "model's own route and also counts an attacking destination, which that model penalises "
        f"({e1['exposed_model_flag']} exposed requests); the routing-based flag used for the other levels misclassifies "
        f"0.6\\% of its requests and gives {e1['conditional_effect_old_flag_pp'][0]:.1f}.}}\\label{{tab:pooled}}",
        "\\begin{tabular}{lrrrrrrr}", "\\toprule",
        "Level & scen. & $T_p$ (\\%) & $T_a$ (\\%) & $T_s$ (p.p.) & SD & $T_s<0$ & elig. (p.p.)\\\\", "\\midrule",
        *rows, "\\bottomrule", "\\end{tabular}", "\\end{table}", ""])


# ---------------------------------------------------------------------------------------------------------
def load_raw(level: str, cols: list[str], series=None, nmax=None) -> pd.DataFrame | None:
    files = sorted((RAW / level).glob("*.csv.gz"))
    if not files:
        return None
    parts = []
    for p in files:
        d = pd.read_csv(p, usecols=lambda c: c in set(cols))
        if series is not None and d.series.iloc[0] not in series:
            continue
        if nmax is not None and int(d.n.iloc[0]) > nmax:
            continue
        parts.append(d)
    return pd.concat(parts, ignore_index=True) if parts else None


C_SERIES = ("grid", "ba3", "er0.3")


def matched_rows():
    """Levels on the matched subset (C_SERIES, n <= 48, seeds 0..19): same graphs, attackers, targets, requests."""
    df = pd.read_csv(STATS / "pooled_matched_C_subset.csv").set_index("level")
    cols = ["epoch", "success", "eligible", "above_threshold", "del_F_phi_plus", "series", "n", "seed"]
    out = []
    for lv in MATCHED_ORDER:
        if lv not in df.index:
            continue
        r = df.loc[lv]
        q = dict(useful_base=np.nan, useful_att=np.nan, F_base=np.nan, Us=np.nan)
        raw = load_raw(lv, cols, series=C_SERIES, nmax=48) if lv in ("B_crn", "B_crn_p1", "C", "C_v2") else None
        if raw is not None:
            raw = raw[raw.seed < 20]
            for ep, key in (("baseline", "base"), ("attack", "att")):
                dl = raw[(raw.epoch == ep) & (raw.success == 1)]
                q[f"useful_{key}"] = (dl.above_threshold == 1).mean()
                if key == "base":
                    q["F_base"] = dl.del_F_phi_plus.mean()
            ub = raw[raw.epoch == "baseline"].groupby(["series", "n", "seed"]).above_threshold.apply(lambda s: s.fillna(0).mean())
            ua = raw[raw.epoch == "attack"].groupby(["series", "n", "seed"]).above_threshold.apply(lambda s: s.fillna(0).mean())
            q["Us"] = 100 * (ub - ua).mean()
        out.append((lv, r, q))
    return out


def table_matched() -> str:
    rows = []
    for lv, r, q in matched_rows():
        numbers[f"matched.{lv}"] = dict(scen=int(r.scenarios), Tp=r.Tp, Ts=r.Ts, lo=r.Ts_lo_t, hi=r.Ts_hi_t,
                                        elig=r.Ts_elig_ratio, **{k: (None if pd.isna(v) else float(v)) for k, v in q.items()})
        useful = "--" if pd.isna(q["useful_base"]) else pct(q["useful_base"])
        fbar = "--" if pd.isna(q["F_base"]) else f(q["F_base"], 3)
        us = "--" if pd.isna(q["Us"]) else f(q["Us"], 3)
        rows.append(f"{LEVEL_LABEL[lv]} & {int(r.scenarios)} & {f(r.Tp)} & {ci(r.Ts, r.Ts_lo_t, r.Ts_hi_t)} & "
                    f"{f(r.Ts_elig_ratio, 1)} & {useful} & {fbar} & {us}\\\\")
    return "\n".join([
        "\\begin{table}[t]", "\\centering\\small",
        "\\caption{All levels on the same 240 scenarios (grid, BA $m{=}3$, ER $p{=}0.3$; $n=12$--$48$; seeds 0--19): "
        "identical graphs, attackers, targets and requests. ``useful'' is the share of baseline deliveries with "
        "$F(\\Phi^+)>0.5$, $\\bar F$ their mean fidelity, and $U_s$ the paired drop in useful deliveries per request "
        "(p.p.); quality is reported only where the simulator computes states.}\\label{tab:matched}",
        "\\begin{tabular}{lrrrrrrr}", "\\toprule",
        "Level & scen. & $T_p$ (\\%) & $T_s$ (p.p.) & elig. (p.p.) & useful & $\\bar F$ & $U_s$ (p.p.)\\\\", "\\midrule",
        *rows, "\\bottomrule", "\\end{tabular}", "\\end{table}", ""])


# ---------------------------------------------------------------------------------------------------------
def table_cost() -> str:
    cols = ["epoch", "eligible", "success", "eg_success", "eg_fail", "pairs_wasted", "latency_ps"]
    rows = []
    for lv in ("B_crn", "B_crn_p1", "C", "C_v2"):
        raw = load_raw(lv, cols)
        if raw is None:
            continue
        for ep in ("baseline", "attack"):
            e = raw[(raw.epoch == ep) & (raw.eligible == 1)]
            lat = e[e.success == 1].latency_ps.mean() / 1e9
            vals = dict(n=len(e), success=100 * e.success.mean(), generated=e.eg_success.mean(), wasted=e.pairs_wasted.mean(),
                        bk_fail=e.eg_fail.mean(), latency_ms=lat)
            numbers[f"cost.{lv}.{ep}"] = vals
            bk = f"{vals['bk_fail']:.0f}" if vals["bk_fail"] >= 100 else f"{vals['bk_fail']:.1f}"
            lat_s = f"{lat:.3f} ms" if lat < 1 else f"{lat:.1f} ms"
            rows.append(f"{LEVEL_LABEL[lv].split(' (')[0]} & {ep} & {vals['success']:.1f}\\% & {vals['generated']:.2f} & "
                        f"{vals['wasted']:.2f} & {bk} & {lat_s}\\\\")
    return "\n".join([
        "\\begin{table}[t]", "\\centering\\small",
        "\\caption{Per eligible request: cost of the attack (non-eligible requests are identical in both arms). B-crn rows use the full design (1680 scenarios); the other rows use the matched 240-scenario subset.}"
        "\\label{tab:cost}",
        "\\begin{tabular}{llrrrrr}", "\\toprule",
        "Level & arm & success & pairs generated & pairs wasted & failed BK attempts & latency of successes\\\\",
        "\\midrule", *rows, "\\bottomrule", "\\end{tabular}", "\\end{table}", ""])


# ---------------------------------------------------------------------------------------------------------
def table_detect() -> str:
    ttd = pd.read_csv(PROC / "monitoring_ttd.csv")
    rows = []
    for key, label in DETECTORS:
        det = []
        for v, _ in VARIANTS:
            p = ttd.loc[ttd.variant == v, f"ttd_{key}"].notna().mean()
            numbers[f"detect.{key}.{v}"] = p
            det.append(f"{p:.2f}" if p else "0")
        fa = ttd[f"ttd_fa_{key}"].astype(float).mean()
        numbers[f"falsealarm.{key}"] = fa
        rows.append(f"{label} & " + " & ".join(det) + f" & {f'{fa:.2f}' if fa else '0'}\\\\")
    nruns = ttd.groupby("variant").size()
    return "\n".join([
        "\\begin{table}[t]", "\\centering\\small",
        f"\\caption{{Probability of detection within 300 attacked requests ({int(nruns.min())} runs per variant) and of a "
        f"false alarm within 150 clean requests (pooled over the {len(ttd)} runs).}}\\label{{tab:detect}}",
        "\\begin{tabular}{lrrrrrr}", "\\toprule",
        "Detector & " + " & ".join(lbl for _, lbl in VARIANTS) + " & false alarm\\\\", "\\midrule",
        *rows, "\\bottomrule", "\\end{tabular}", "\\end{table}", ""])


# ---------------------------------------------------------------------------------------------------------
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="exit 1 if a regenerated table differs from the file on disk")
    args = ap.parse_args(argv)
    tables = {"pooled": table_pooled(), "matched": table_matched(), "cost": table_cost(), "detect": table_detect()}
    OUT.mkdir(parents=True, exist_ok=True)
    stale = []
    for name, tex in tables.items():
        path = OUT / f"{name}.tex"
        body = "% generated by scripts/make_paper_tables.py; do not edit by hand\n" + tex
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != body:
                stale.append(name)
        else:
            path.write_text(body, encoding="utf-8")
    if args.check:
        print("stale tables:", stale or "none")
        return 1 if stale else 0
    (PROC / "paper_numbers.json").write_text(json.dumps(numbers, indent=1, default=float), encoding="utf-8")
    print(f"wrote {len(tables)} tables to {OUT.relative_to(ROOT)} and paper_numbers.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
