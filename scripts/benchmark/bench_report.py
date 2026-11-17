"""Benchmark tables and figures from versioned evaluation outputs (docs/benchmark/00_protocol.md §6).

Inputs: ``bench_evaluate.py`` output dir (scenario_results.parquet, thresholds.csv) and the ``bench_series.py`` dirs
(for window-level PR-AUC / ROC-AUC). Every number is computed here from those files; nothing is typed by hand.

Outputs (``--out``): CSV + Markdown tables ``T1_detection``, ``T2_delay``, ``T3_attack_vs_benign``,
``T4_localization``, ``T5_r1r2``, ``T6_budget``, ``T7_window_auc``, ``T8_ood``; figures ``F1``-``F4`` (PNG); and
``predictions_test.parquet`` (per scenario x method: alarm, delay, suspects) for audit.
"""
from __future__ import annotations

import argparse
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import average_precision_score, roc_auc_score  # noqa: E402

from qra.benchmark import evaluate as E  # noqa: E402
from qra.benchmark.detectors import METHOD_VIEW  # noqa: E402
from qra.benchmark.mdtable import md_table  # noqa: E402

SEL = 3.841458820694124
BOOT = 1000
# methods with a localizer (bench_evaluate.LOC_METHODS)
LOC_METHOD_NAMES = ("glr_quantum", "glr_endpoint", "glr_ctrl", "glr_joint", "glr_joint_full", "route_anom",
                    "cusum_node_src")


def view_of(m: str) -> str:
    if m.startswith("ml_"):
        return m.split("_", 2)[2]
    return METHOD_VIEW.get(m, "?")


def family_of(m: str) -> str:
    return "learned" if m.startswith("ml_") else ("qnt_glr" if m.startswith("glr_") else "baseline")


def ci(df, group, fn):
    est, lo, hi = E.bootstrap(df, group, fn, n=BOOT)
    return est, lo, hi


def fmt_ci(est, lo, hi, d=2):
    if not np.isfinite(est):
        return ""
    if not np.isfinite(lo):
        return f"{est:.{d}f}"
    return f"{est:.{d}f} [{lo:.{d}f}, {hi:.{d}f}]"


def write(df: pd.DataFrame, out: Path, name: str, title: str, note: str = "") -> None:
    df.to_csv(out / f"{name}.csv", index=False)
    (out / f"{name}.md").write_text(f"# {title}\n\n{note}\n\n{md_table(df)}\n", encoding="utf-8")


def detection_table(R: pd.DataFrame) -> pd.DataFrame:
    rows = []
    ep = R[R.kind != "none"]
    for (prof, meth, b), g in R.groupby(["profile", "method", "budget"]):
        fa_h = (g.n_fa.sum() + g.n_pre_action.fillna(0).sum()) / max(g.clean_hours.sum(), 1e-9)
        none = g[g.kind == "none"]
        p_fa = float((none.n_fa > 0).mean()) if len(none) else np.nan
        for cond, ge in ep[(ep.profile == prof) & (ep.method == meth) & (ep.budget == b)].groupby("condition"):
            act = ge[ge.n_actions > 0]
            d_all = ci(ge, "seed", lambda d: float(d.detected.fillna(False).astype(bool).mean()))
            d_act = ci(act, "seed", lambda d: float(d.detected.fillna(False).astype(bool).mean())) if len(act) else (np.nan,) * 3
            det = ge[ge.detected.fillna(False).astype(bool)]
            rows.append(dict(profile=prof, method=meth, view=view_of(meth), family=family_of(meth), budget=b,
                             condition=cond, n_episodes=len(ge), n_with_action=len(act),
                             det_all=d_all[0], det_all_ci=fmt_ci(*d_all), det_action=d_act[0], det_action_ci=fmt_ci(*d_act),
                             fa_per_clean_hour=fa_h, p_fa_clean_scenario=p_fa,
                             median_delay_action_s=float(det.delay_action_s.median()) if len(det) else np.nan,
                             median_measured_pairs=float(det.cost_measured_pairs.median()) if "cost_measured_pairs" in det and len(det) else np.nan,
                             median_requests=float(det.cost_requests.median()) if "cost_requests" in det and len(det) else np.nan))
    return pd.DataFrame(rows)


def delay_curve(R: pd.DataFrame, horizons=(15, 30, 60, 120, 240)) -> pd.DataFrame:
    """Cumulative probability of detection by delay since the first action (censored episodes stay in the
    denominator; only episodes with >= 1 action)."""
    rows = []
    ep = R[(R.kind == "attack") & (R.n_actions > 0)]
    for (prof, meth, b, cond), g in ep.groupby(["profile", "method", "budget", "condition"]):
        d = g.delay_action_s.to_numpy(float)
        row = dict(profile=prof, method=meth, budget=b, condition=cond, n=len(g),
                   never_detected=float(np.mean(~np.isfinite(d))))
        for h in horizons:
            row[f"P(delay<={h}s)"] = float(np.mean(np.isfinite(d) & (d <= h)))
        rows.append(row)
    return pd.DataFrame(rows)


def attack_vs_benign(R: pd.DataFrame) -> pd.DataFrame:
    rows = []
    ep = R[R.kind != "none"]
    for (prof, meth, b), g in ep.groupby(["profile", "method", "budget"]):
        row = dict(profile=prof, method=meth, budget=b)
        for kind in ("attack", "benign"):
            gk = g[(g.kind == kind) & (g.n_actions > 0)]
            row[f"alarm_rate_{kind}"] = float(gk.alarm_in_episode.fillna(False).astype(bool).mean()) if len(gk) else np.nan
            if "att_alarm_sel" in gk:
                det = gk[gk.detected.fillna(False).astype(bool)]
                row[f"selective_attrib_{kind}"] = float((det.att_alarm_sel.fillna(0) >= SEL).mean()) if len(det) else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


LOC_POINTS = ("alarm", "acc60", "acc120", "oracle")   # bench_evaluate.py: alarm, alarm + h (accumulated), oracle


def _loc_metrics(g: pd.DataFrame, tag: str, other: pd.Series | None = None) -> dict:
    """Localization metrics of point ``tag`` over the episodes ``g`` (all with >= 1 action). End to end: the
    denominator is every episode (an episode without an alarm, or without a localization, is a failure).
    Conditional: among the episodes localized at that point (alarm raised for the operational points)."""
    n = len(g)
    col = f"loc_{tag}_reason"
    if col not in g:
        return dict(n=n, n_localized=0)
    has = g[col].notna().to_numpy()
    truth = g.node_uid.astype(str).to_numpy()
    top = g[f"loc_{tag}_top"].astype(object).to_numpy()
    sets = g[f"loc_{tag}_set"].fillna("").astype(str).str.split("|").to_numpy()
    abst = g[f"loc_{tag}_abstain"].astype("boolean").fillna(True).to_numpy(bool)
    ok = np.array([h and a == t for h, a, t in zip(has, top, truth)])
    in3 = np.array([h and t in s[:3] for h, t, s in zip(has, truth, sets)])
    cov = np.array([h and t in s for h, t, s in zip(has, truth, sets)])
    wrong = np.array([h and a is not None and a == a and a != t for h, a, t in zip(has, top, truth)])
    k = int(has.sum())
    out = dict(n=n, n_localized=k, top1_e2e=ok.mean() if n else np.nan, top3_e2e=in3.mean() if n else np.nan,
               coverage_e2e=cov.mean() if n else np.nan, innocent_e2e=wrong.mean() if n else np.nan,
               top1_cond=ok[has].mean() if k else np.nan, abstain_cond=abst[has].mean() if k else np.nan,
               set_size_cond=float(np.mean([len([x for x in s if x]) for s in sets[has]])) if k else np.nan,
               tie_cond=float((g[col][has] == "tie").mean()) if k else np.nan)
    if other is not None:
        oth = other.astype(str).to_numpy()
        out["both_suspected_cond"] = (float(np.mean([t in s and o in s for t, o, s in zip(truth[has], oth[has], sets[has])]))
                                      if k else np.nan)
        out["other_accused_e2e"] = float(np.mean([h and a == o for h, a, o in zip(has, top, oth)])) if n else np.nan
    return out


def localization_table(R: pd.DataFrame) -> pd.DataFrame:
    rows = []
    ep = R[(R.kind != "none") & (R.n_actions > 0) & R.method.isin(LOC_METHOD_NAMES)]
    for (prof, meth, b, cond), g in ep.groupby(["profile", "method", "budget", "condition"]):
        for tag in LOC_POINTS:
            rows.append(dict(profile=prof, method=meth, budget=b, condition=cond, point=tag, **_loc_metrics(g, tag)))
    return pd.DataFrame(rows)


def r1r2_table(R: pd.DataFrame) -> pd.DataFrame:
    rows = []
    rr = R[(R.family == "r1r2") & (R.kind != "none") & (R.n_actions > 0) & R.method.isin(LOC_METHOD_NAMES)]
    for (prof, meth, b, routing, cond), g in rr.groupby(["profile", "method", "budget", "routing", "condition"]):
        for tag in LOC_POINTS:
            rows.append(dict(profile=prof, method=meth, budget=b, routing=routing, condition=cond, point=tag,
                             detected=float(g.detected.fillna(False).astype(bool).mean()),
                             **_loc_metrics(g, tag, g.other_uid if "other_uid" in g else None)))
    return pd.DataFrame(rows)


def window_auc(series_dirs, meta: pd.DataFrame, methods=None) -> pd.DataFrame:
    rows = []
    test = meta[meta.split == "test"].set_index("scenario_id")
    for d in series_dirs:
        S = pd.read_parquet(Path(d) / "series")
        F = pd.read_parquet(Path(d) / "features", columns=["scenario_id", "budget", "t", "label_exec"])
        S = S[S.scenario_id.isin(test.index)]
        lab = F.groupby(["scenario_id", "t"]).label_exec.max().rename("y").reset_index()
        S = S.merge(lab, on=["scenario_id", "t"], how="inner")
        S["profile"] = S.scenario_id.map(test.profile)
        for (prof, meth, b), g in S.groupby(["profile", "method", "budget"]):
            if methods and meth not in methods:
                continue
            y = g.y.to_numpy()
            if y.sum() == 0 or y.sum() == len(y):
                continue
            rows.append(dict(profile=prof, method=meth, budget=b, n_windows=len(y), prevalence=float(y.mean()),
                             pr_auc=float(average_precision_score(y, g.score)), roc_auc=float(roc_auc_score(y, g.score))))
    return pd.DataFrame(rows)


def fig_detection(T1: pd.DataFrame, out: Path, budget_q: float) -> None:
    keep = ["cusum_src", "glr_endpoint", "cusum_node_src", "glr_ctrl", "parity_cusum_src", "glr_quantum", "glr_joint",
            "glr_joint_full", "ml_lr_joint_full", "ml_tree_joint_full"]
    t = T1[T1.method.isin(keep) & ((T1.budget == -1) | (T1.budget == budget_q))]
    conds = [c for c in ("abort", "operation_success", "benign_avail", "benign_integ") if c in t.condition.unique()]
    profs = sorted(t.profile.unique())
    fig, axes = plt.subplots(len(profs), len(conds), figsize=(3.2 * len(conds), 2.6 * len(profs)), squeeze=False,
                             sharey=True)
    for i, p in enumerate(profs):
        for j, c in enumerate(conds):
            ax = axes[i, j]
            g = t[(t.profile == p) & (t.condition == c)].set_index("method").reindex(keep).dropna(subset=["det_action"])
            ax.barh(range(len(g)), g.det_action, color="#4C72B0")
            ax.set_yticks(range(len(g)))
            ax.set_yticklabels(g.index, fontsize=7)
            ax.set_xlim(0, 1)
            ax.set_title(f"{p} / {c}", fontsize=8)
            ax.tick_params(axis="x", labelsize=7)
    fig.suptitle(f"Episode detection (episodes with action), FA budget 1/clean hour; G3 budget {budget_q}", fontsize=9)
    fig.tight_layout()
    fig.savefig(out / "F1_detection.png", dpi=150)
    plt.close(fig)


def fig_budget(T1: pd.DataFrame, out: Path) -> None:
    meths = ["parity_cusum_src", "glr_quantum", "glr_joint", "glr_joint_full"]
    t = T1[T1.method.isin(meths) & (T1.condition == "operation_success") & (T1.budget >= 0)]
    if not len(t):
        return
    profs = sorted(t.profile.unique())
    fig, axes = plt.subplots(1, len(profs), figsize=(3.4 * len(profs), 2.8), squeeze=False, sharey=True)
    for i, p in enumerate(profs):
        ax = axes[0, i]
        for m in meths:
            g = t[(t.profile == p) & (t.method == m)].sort_values("budget")
            ax.plot(g.budget, g.det_action, marker="o", label=m)
        ax.set_xscale("symlog", linthresh=0.05)
        ax.set_title(p, fontsize=8)
        ax.set_xlabel("fraction of delivered pairs measured", fontsize=8)
        ax.set_ylim(0, 1)
    axes[0, 0].set_ylabel("detection (operation_success)", fontsize=8)
    axes[0, -1].legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(out / "F3_budget.png", dpi=150)
    plt.close(fig)


def fig_delay(R: pd.DataFrame, out: Path, budget_q: float) -> None:
    meths = ["cusum_node_src", "glr_ctrl", "glr_endpoint", "glr_quantum", "glr_joint_full"]
    ep = R[(R.kind == "attack") & (R.n_actions > 0) & R.method.isin(meths) & ((R.budget == -1) | (R.budget == budget_q))]
    conds = [c for c in ("abort", "operation_success") if c in ep.condition.unique()]
    if not conds:
        return
    fig, axes = plt.subplots(1, len(conds), figsize=(4.2 * len(conds), 3.0), squeeze=False)
    grid = np.linspace(0, 300, 121)
    for j, c in enumerate(conds):
        ax = axes[0, j]
        for m in meths:
            d = ep[(ep.condition == c) & (ep.method == m)].delay_action_s.to_numpy(float)
            if len(d):
                ax.plot(grid, [np.mean(np.isfinite(d) & (d <= x)) for x in grid], label=m)
        ax.set_title(c, fontsize=9)
        ax.set_xlabel("delay since first action (s)", fontsize=8)
        ax.set_ylim(0, 1)
    axes[0, 0].set_ylabel("P(detected by delay); censored in denominator", fontsize=8)
    axes[0, -1].legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(out / "F2_delay.png", dpi=150)
    plt.close(fig)


def fig_r1r2(T5: pd.DataFrame, out: Path) -> None:
    if not len(T5):
        return
    cols = ("top1_e2e", "tie_cond", "other_accused_e2e")
    t = T5[T5.point == "acc120"].groupby(["routing", "method"])[list(cols)].mean().reset_index()
    if not len(t):
        return
    meths = sorted(t.method.unique())
    fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True)
    for ax, col in zip(axes, cols):
        for k, r in enumerate(("shortest", "diverse")):
            g = t[t.routing == r].set_index("method").reindex(meths)
            ax.barh(np.arange(len(meths)) + 0.4 * k, g[col], height=0.4, label=r)
        ax.set_yticks(np.arange(len(meths)) + 0.2)
        ax.set_yticklabels(meths, fontsize=7)
        ax.set_xlim(0, 1)
        ax.set_title(col, fontsize=8)
    axes[-1].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out / "F4_r1r2.png", dpi=150)
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval", required=True)
    ap.add_argument("--series", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    ap.add_argument("--budget", type=float, default=0.2, help="G3 budget used in the headline figure")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    R = pd.read_parquet(Path(a.eval) / "scenario_results.parquet")
    meta = pd.read_csv(Path(a.eval) / "meta.csv")
    R["detected"] = R.detected.astype("boolean")
    ind, ood = R[~R.ood], R[R.ood]
    T1 = detection_table(ind)
    write(T1, out, "T1_detection", "Detection and false alarms (test split, in distribution)",
          "det_action: episodes with >= 1 executed action; det_all: every episode (operational). FA per clean hour "
          "includes pre-action alarms. 95 % CI: bootstrap over seed groups.")
    write(delay_curve(ind), out, "T2_delay", "Cumulative detection by delay since the first action (censored kept)")
    write(attack_vs_benign(ind), out, "T3_attack_vs_benign", "Alarms in attack vs magnitude-matched benign episodes")
    T4 = localization_table(ind)
    write(T4, out, "T4_localization", "Localization at the end of the episode (end to end) and at the alarm")
    T5 = r1r2_table(ind)
    write(T5, out, "T5_r1r2", "Controlled ambiguity case: R1/R2 with shortest vs diverse routing")
    write(T1[(T1.budget >= 0)], out, "T6_budget", "Detection vs G3 measurement budget (quantum and joint views)")
    if a.series:
        write(window_auc(a.series, meta), out, "T7_window_auc", "Window-level PR-AUC (with prevalence) and ROC-AUC")
    if len(ood):
        write(detection_table(ood), out, "T8_ood", "Out-of-distribution topology (thresholds from in distribution)")
    fig_detection(T1, out, a.budget)
    fig_delay(ind, out, a.budget)
    fig_budget(T1, out)
    fig_r1r2(T5, out)
    keep = [c for c in R.columns if not c.startswith("costact_")]
    R[keep].to_parquet(out / "predictions_test.parquet", index=False)
    print(f"report: {len(T1)} detection rows; {len(T4)} localization rows; {len(T5)} r1r2 rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
