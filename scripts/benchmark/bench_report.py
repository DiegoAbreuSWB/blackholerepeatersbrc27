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


def arm_label(df: pd.DataFrame) -> pd.Series:
    """Exposure arm of each row: target share | target destinations | attack intensity."""
    share = df.target_share.astype(float).map(lambda x: "uniform" if not np.isfinite(x) else f"{x:.3f}")
    dest = df.target_dest.fillna("uniform") if "target_dest" in df else pd.Series("uniform", index=df.index)
    return share + "|" + dest.astype(str) + "|q" + df.intensity.astype(float).map(lambda q: f"{q:g}")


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


GROUP = ["exp", "profile"]          # experiment (main | r1r2 | ood) and physics profile
ARM = ["exposure"]                  # exposure arm: target share | target destinations | intensity


def boot_rate(df: pd.DataFrame, col: str, group: str = "seed", n: int = BOOT, seed: int = 12345):
    """Rate of a 0/1 column with a percentile 95 % interval from resampling whole seed groups (the condition twins
    of a seed stay together, so pairing is preserved). Vectorised: per-group sums and counts."""
    if not len(df):
        return np.nan, np.nan, np.nan
    g = df.groupby(group)[col].agg(["sum", "count"])
    k, m = g["sum"].to_numpy(float), g["count"].to_numpy(float)
    est = k.sum() / m.sum()
    if len(g) < 2:
        return est, np.nan, np.nan
    idx = np.random.default_rng(seed).integers(0, len(g), size=(n, len(g)))
    vals = k[idx].sum(axis=1) / np.maximum(m[idx].sum(axis=1), 1e-12)
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return float(est), float(lo), float(hi)


def censored_median(d: np.ndarray) -> float:
    """Median delay with undetected episodes as +inf (inf when fewer than half are detected)."""
    if not len(d):
        return np.nan
    return float(np.median(np.where(np.isfinite(d), d, np.inf)))


def fa_table(R: pd.DataFrame) -> pd.DataFrame:
    """False alarms per clean hour (pre-action alarms included) per experiment, profile, method and budget, pooled
    over arms (the calibration target) and per exposure arm."""
    rows = []
    for keys, g in R.groupby(GROUP + ["method", "budget"]):
        base = dict(zip(GROUP + ["method", "budget"], keys))
        for arm, ga in [("all", g)] + list(g.groupby("exposure")):
            # clean segments plus the pre-action part of each episode (its alarms are false alarms too)
            hours = ga.clean_hours.sum() + (ga.pre_action_hours.fillna(0).sum() if "pre_action_hours" in ga else 0.0)
            n_fa = ga.n_fa.sum() + ga.n_pre_action.fillna(0).sum()
            none = ga[ga.kind == "none"]
            det = ga.detected.fillna(False).astype(bool)
            d_att, d_ben = int((det & (ga.kind == "attack")).sum()), int((det & (ga.kind == "benign")).sum())
            alarms = d_att + d_ben + n_fa
            rows.append(dict(base, exposure=arm, clean_hours=hours, n_false_alarms=int(n_fa),
                             fa_per_clean_hour=n_fa / max(hours, 1e-9),
                             p_fa_clean_scenario=float((none.n_fa > 0).mean()) if len(none) else np.nan,
                             n_detect_attack=d_att, n_detect_benign=d_ben,
                             # episode-level precision: share of first alarms that mark an anomaly / an attack
                             precision_anomaly=(d_att + d_ben) / alarms if alarms else np.nan,
                             precision_attack=d_att / alarms if alarms else np.nan))
    return pd.DataFrame(rows)


def detection_table(R: pd.DataFrame, FA: pd.DataFrame) -> pd.DataFrame:
    rows = []
    fa = FA.set_index(GROUP + ["method", "budget", "exposure"]).fa_per_clean_hour
    ep = R[R.kind != "none"].copy()
    ep["det"] = ep.detected.fillna(False).astype(bool).astype(float)
    for keys, ge in ep.groupby(GROUP + ["method", "budget"] + ARM + ["condition"]):
        k = dict(zip(GROUP + ["method", "budget"] + ARM + ["condition"], keys))
        act = ge[ge.n_actions > 0]
        d_all, d_act = boot_rate(ge, "det"), boot_rate(act, "det")
        det = ge[ge.det > 0]
        delays = act.delay_action_s.to_numpy(float)
        rows.append(dict(k, view=view_of(k["method"]), family=family_of(k["method"]), n_episodes=len(ge),
                         n_with_action=len(act), det_all=d_all[0], det_all_ci=fmt_ci(*d_all),
                         det_action=d_act[0], det_action_ci=fmt_ci(*d_act),
                         fa_per_clean_hour=fa.get((k["exp"], k["profile"], k["method"], k["budget"], "all"), np.nan),
                         fa_per_clean_hour_arm=fa.get((k["exp"], k["profile"], k["method"], k["budget"],
                                                       k["exposure"]), np.nan),
                         median_delay_action_cens_s=censored_median(delays),
                         median_delay_action_det_s=float(det.delay_action_s.median()) if len(det) else np.nan,
                         median_measured_pairs_det=float(det.cost_measured_pairs.median())
                         if "cost_measured_pairs" in det and len(det) else np.nan,
                         median_requests_det=float(det.cost_requests.median()) if "cost_requests" in det and len(det)
                         else np.nan))
    return pd.DataFrame(rows)


def delay_curve(R: pd.DataFrame, horizons=(15, 30, 60, 120, 240)) -> pd.DataFrame:
    """Cumulative probability of detection by delay since the first action and since the onset (censored episodes
    stay in the denominator; only episodes with >= 1 action); pre-action alarm share by a fixed rule."""
    rows = []
    ep = R[(R.kind == "attack") & (R.n_actions > 0)]
    for keys, g in ep.groupby(GROUP + ["method", "budget"] + ARM + ["condition"]):
        d = g.delay_action_s.to_numpy(float)
        d_on = g.delay_on_s.to_numpy(float)
        row = dict(zip(GROUP + ["method", "budget"] + ARM + ["condition"], keys), n=len(g),
                   never_detected=float(np.mean(~np.isfinite(d))),
                   share_with_pre_action_alarm=float((g.n_pre_action.fillna(0) > 0).mean()),
                   median_delay_action_cens_s=censored_median(d), median_delay_onset_cens_s=censored_median(d_on))
        for h in horizons:
            row[f"P(delay<={h}s)"] = float(np.mean(np.isfinite(d) & (d <= h)))
        rows.append(row)
    return pd.DataFrame(rows)


def attack_vs_benign(R: pd.DataFrame) -> pd.DataFrame:
    """Alarm rate in attack vs magnitude-matched benign episodes (with >= 1 action) and, among detected ones, the
    share attributed as selective (GLR selective - non-selective >= chi2_1(0.95)) at the alarm and after 120 s."""
    rows = []
    ep = R[R.kind != "none"]
    for keys, g in ep.groupby(GROUP + ["method", "budget"] + ARM):
        row = dict(zip(GROUP + ["method", "budget"] + ARM, keys))
        for kind in ("attack", "benign"):
            gk = g[(g.kind == kind) & (g.n_actions > 0)]
            row[f"n_{kind}"] = len(gk)
            row[f"alarm_rate_{kind}"] = float(gk.alarm_in_episode.fillna(False).astype(bool).mean()) if len(gk) else np.nan
            det = gk[gk.detected.fillna(False).astype(bool)]
            for tag in ("alarm", "acc120"):
                c = f"att_{tag}_sel"
                if c in det:
                    row[f"selective_{tag}_{kind}"] = float((det[c].fillna(0) >= SEL).mean()) if len(det) else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def cost_table(R: pd.DataFrame) -> pd.DataFrame:
    """Direct cost of the evidence up to the alarm (detected attack episodes with action): requests issued,
    application pairs consumed by measurement, elementary pairs generated / wasted and aggregated BK attempts,
    from the onset and from the first action. Medians and the share detected (the cost is conditional on it)."""
    rows = []
    ep = R[(R.kind == "attack") & (R.n_actions > 0)]
    cols = ["requests", "measured_pairs", "eg_pairs", "wasted_pairs", "bk_attempts"]
    for keys, g in ep.groupby(GROUP + ["method", "budget"] + ARM + ["condition"]):
        det = g[g.detected.fillna(False).astype(bool)]
        row = dict(zip(GROUP + ["method", "budget"] + ARM + ["condition"], keys), n=len(g), n_detected=len(det))
        for c in cols:
            for pre in ("cost", "costact"):
                col = f"{pre}_{c}"
                row[f"med_{col}"] = float(det[col].median()) if col in det and len(det) else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def saturation(series_dirs, meta: pd.DataFrame) -> pd.DataFrame:
    """Operating regime of each experiment, profile, arm and condition: share of requests rejected at reservation
    (contention), failed at a swap, timed out and delivered (observable outcomes, all splits)."""
    parts = [pd.read_parquet(Path(d) / "budget") for d in series_dirs if (Path(d) / "budget").exists()]
    if not parts:
        return pd.DataFrame()
    B = pd.concat(parts, ignore_index=True)
    if "n_rejected" not in B:
        return pd.DataFrame()
    B = B[B.budget == B.groupby("scenario_id").budget.transform("min")]
    B = B.merge(meta[["scenario_id", "exp", "profile", "exposure", "condition"]], on="scenario_id", how="inner")
    rows = []
    for keys, g in B.groupby(["exp", "profile", "exposure", "condition"]):
        n = g.n_requests.sum()
        rows.append(dict(zip(["exp", "profile", "exposure", "condition"], keys), n_scenarios=len(g),
                         rejected=g.n_rejected.sum() / n, fail_swap=g.n_fail_swap.sum() / n,
                         timeout=g.n_timeout.sum() / n, delivered=g.n_delivered.sum() / n))
    return pd.DataFrame(rows)


def sampling_cost(series_dirs, meta: pd.DataFrame) -> pd.DataFrame:
    """Steady cost of the observation policy per budget: delivered and measured (consumed) application pairs per
    hour of operation, from every scenario (not only detected ones)."""
    parts = [pd.read_parquet(Path(d) / "budget") for d in series_dirs if (Path(d) / "budget").exists()]
    if not parts:
        return pd.DataFrame()
    B = pd.concat(parts, ignore_index=True).merge(meta[["scenario_id", "exp", "profile", "exposure"]],
                                                  on="scenario_id", how="inner")
    rows = []
    for keys, g in B.groupby(["exp", "profile", "budget"]):
        hours = g.t_end.sum() / 1e12 / 3600
        rows.append(dict(zip(["exp", "profile", "budget"], keys), n_scenarios=len(g), hours=hours,
                         delivered_per_hour=g.n_delivered.sum() / hours, measured_per_hour=g.n_measured.sum() / hours,
                         measured_fraction=g.n_measured.sum() / max(g.n_delivered.sum(), 1)))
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
    est, lo, hi = boot_rate(g.assign(_ok=ok.astype(float)), "_ok") if n else (np.nan,) * 3
    out = dict(n=n, n_localized=k, top1_e2e=ok.mean() if n else np.nan, top1_e2e_ci=fmt_ci(est, lo, hi), top3_e2e=in3.mean() if n else np.nan,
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
    for keys, g in ep.groupby(GROUP + ["method", "budget"] + ARM + ["condition"]):
        for tag in LOC_POINTS:
            rows.append(dict(zip(GROUP + ["method", "budget"] + ARM + ["condition"], keys), point=tag,
                             **_loc_metrics(g, tag)))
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


def window_auc(series_dirs, meta: pd.DataFrame, ml_series: Path | None = None, methods=None) -> pd.DataFrame:
    """Window-level PR-AUC (with the prevalence of windows containing an executed action) and ROC-AUC on the test
    split, per experiment, profile, method and budget, pooled over the exposure arms ("all") and per arm. Fixed
    detectors come from the series dirs, learned ones (and the metadata-only control) from the evaluation output.
    Windows of one scenario are not independent: these are descriptive, not tests."""
    test = meta[meta.split == "test"].set_index("scenario_id")
    parts, labs = [], []
    for d in series_dirs:
        S = pd.read_parquet(Path(d) / "series", columns=["scenario_id", "budget", "method", "t", "score"])
        parts.append(S[S.scenario_id.isin(test.index)])
        F = pd.read_parquet(Path(d) / "features", columns=["scenario_id", "t", "label_exec"])
        labs.append(F[F.scenario_id.isin(test.index)].groupby(["scenario_id", "t"]).label_exec.max().rename("y"))
    if ml_series is not None and Path(ml_series).exists():
        M = pd.read_parquet(ml_series, columns=["scenario_id", "budget", "method", "t", "score"])
        parts.append(M[M.scenario_id.isin(test.index)])
    S = pd.concat(parts, ignore_index=True).merge(pd.concat(labs).reset_index(), on=["scenario_id", "t"], how="inner")
    for c in ("profile", "exp", "exposure"):
        S[c] = S.scenario_id.map(test[c])
    rows = []
    for keys, g in S.groupby(["exp", "profile", "method", "budget"]):
        if methods and keys[2] not in methods:
            continue
        for arm, ga in [("all", g)] + list(g.groupby("exposure")):
            y = ga.y.to_numpy()
            if y.sum() == 0 or y.sum() == len(y):
                continue
            rows.append(dict(zip(["exp", "profile", "method", "budget"], keys), exposure=arm, n_windows=len(y),
                             n_scenarios=ga.scenario_id.nunique(), prevalence=float(y.mean()),
                             pr_auc=float(average_precision_score(y, ga.score)),
                             roc_auc=float(roc_auc_score(y, ga.score))))
    return pd.DataFrame(rows)


def fig_detection(T1: pd.DataFrame, out: Path, budget_q: float, arm: str) -> None:
    keep = ["cusum_src", "glr_endpoint", "cusum_node_src", "glr_ctrl", "parity_cusum_src", "glr_quantum", "glr_joint",
            "glr_joint_full", "ml_lr_joint_full", "ml_tree_joint_full"]
    t = T1[T1.method.isin(keep) & ((T1.budget == -1) | (T1.budget == budget_q)) & (T1.exp == "main")
           & (T1.exposure == arm)]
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
    fig.suptitle(f"Episode detection (episodes with action), FA budget 1/clean hour; G3 budget {budget_q}; {arm}",
                 fontsize=9)
    fig.tight_layout()
    fig.savefig(out / "F1_detection.png", dpi=150)
    plt.close(fig)


def fig_budget(T1: pd.DataFrame, out: Path, arm: str) -> None:
    meths = ["parity_cusum_src", "glr_quantum", "glr_joint", "glr_joint_full"]
    t = T1[T1.method.isin(meths) & (T1.condition == "operation_success") & (T1.budget >= 0) & (T1.exp == "main")
           & (T1.exposure == arm)]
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


def fig_delay(R: pd.DataFrame, out: Path, budget_q: float, arm: str) -> None:
    meths = ["cusum_node_src", "glr_ctrl", "glr_endpoint", "glr_quantum", "glr_joint_full"]
    ep = R[(R.kind == "attack") & (R.n_actions > 0) & R.method.isin(meths) & ((R.budget == -1) | (R.budget == budget_q))
           & (R.exp == "main") & (R.exposure == arm) & (R.profile == "ideal")]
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
        ax.set_title(f"{c} (ideal profile)", fontsize=9)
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
    for df in (R, meta):
        df["exposure"] = arm_label(df)
    R["exp"] = np.where(R.ood, "ood", np.where(R.family.eq("r1r2"), "r1r2", "main"))
    ood_ids = set(R.loc[R.ood, "scenario_id"])
    meta["exp"] = np.where(meta.scenario_id.isin(ood_ids), "ood", np.where(meta.family.eq("r1r2"), "r1r2", "main"))
    FA = fa_table(R)
    write(FA, out, "T0_false_alarms", "False alarms per clean hour on the test split (target: 1 per clean hour)",
          "Pre-action alarms count as false alarms. 'all' pools the exposure arms of a profile.")
    T1 = detection_table(R, FA)
    write(T1, out, "T1_detection", "Episode detection (test split)",
          "det_action: episodes with >= 1 executed action; det_all: every episode (operational denominator). "
          "95 % CI: percentile bootstrap over seeds (condition twins resampled together). Delay medians: 'cens' "
          "counts undetected episodes as +inf; 'det' is among detected only (not an estimate of the delay).")
    write(delay_curve(R), out, "T2_delay", "Cumulative detection by delay since the first action (censored kept)")
    write(attack_vs_benign(R), out, "T3_attack_vs_benign", "Alarms in attack vs magnitude-matched benign episodes")
    T4 = localization_table(R)
    write(T4, out, "T4_localization", "Localization at the alarm, accumulated after it, and oracle upper bound",
          "e2e: denominator = every episode with action (no alarm = failure); cond: among localized episodes. "
          "oracle: evidence accumulated from the true onset (uses the ground truth; upper bound only).")
    T5 = r1r2_table(R[R.exp == "r1r2"])
    write(T5, out, "T5_r1r2", "Controlled ambiguity case: R1/R2 with shortest vs diverse routing")
    write(T1[(T1.budget >= 0)], out, "T6_budget", "Detection vs G3 measurement budget (quantum and joint views)")
    if a.series:
        write(window_auc(a.series, meta, Path(a.eval) / "ml_series.parquet"), out, "T7_window_auc",
              "Window-level PR-AUC (with prevalence) and ROC-AUC, test split",
              "Includes the learned detectors and the metadata-only control (ml_lr_meta). Windows are not "
              "independent; descriptive only.")
        write(sampling_cost(a.series, meta), out, "T10_sampling_cost",
              "Steady cost of the measurement policy: application pairs consumed per hour")
        write(saturation(a.series, meta), out, "T11_saturation",
              "Operating regime: share of requests rejected, failed at a swap, timed out and delivered")
    write(cost_table(R), out, "T9_cost_to_alarm", "Direct cost of the evidence until the alarm (detected episodes)")
    arms = sorted(R[R.exp == "main"].exposure.unique())
    for arm in arms:
        tag = arm.replace("|", "_").replace("/", "-")
        fig_detection(T1, out, a.budget, arm)
        (out / "F1_detection.png").replace(out / f"F1_detection_{tag}.png") if (out / "F1_detection.png").exists() else None
        fig_delay(R, out, a.budget, arm)
        (out / "F2_delay.png").replace(out / f"F2_delay_{tag}.png") if (out / "F2_delay.png").exists() else None
        fig_budget(T1, out, arm)
        (out / "F3_budget.png").replace(out / f"F3_budget_{tag}.png") if (out / "F3_budget.png").exists() else None
    fig_r1r2(T5, out)
    keep = [c for c in R.columns if not c.startswith("costact_")]
    R[keep].to_parquet(out / "predictions_test.parquet", index=False)
    print(f"report: {len(T1)} detection rows; {len(T4)} localization rows; {len(T5)} r1r2 rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
