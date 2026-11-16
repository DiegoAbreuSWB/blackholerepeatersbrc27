"""Aggregate paired replication runs and draw the GATE 5 figures.

Inputs : results/raw/<exp>/<level>/*.csv.gz  (per-request rows, both epochs)
Outputs: results/processed/<exp>_runs.csv     one row per (level, series, n, seed, epoch)
         results/processed/<exp>_paired.csv   one row per scenario: Ts and conditional differences
         results/processed/<exp>_summary.csv  mean, 95 % CI, sd, share Ts<0 per (level, series, n)
         results/processed/<exp>_unpaired_original_design.csv  A_orig, paper's unpaired estimator
         results/figures/*.png
Ts is in percentage points (as in the original code): Ts = T_baseline - T_attack, T = 100 * successes / requests.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

# reference categorical palette, fixed order (slots 1-4), plus marker shapes as secondary encoding
C = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
MK = ["o", "s", "^", "D", "v"]
INK, MUTED, GRID = "#1f1f1e", "#6b6b66", "#dcdcd6"
LEVEL_LABEL = {"A_orig": "A-orig (código original)", "A_swap": "A-swap (0.8 por swap)",
               "B": "B (SeQUeNCe ideal, fracamente pareado)", "B_crn": "B-crn (SeQUeNCe ideal, NAC por requisição)",
               "C": "C (SeQUeNCe físico NV, NAC)"}
FAMILY = {"grid": ["grid"], "ba": ["ba1", "ba3", "ba5"], "er": ["er0.1", "er0.3", "er0.5"]}
SERIES_LABEL = {"grid": "grade", "ba1": "m=1", "ba3": "m=3", "ba5": "m=5",
                "er0.1": "p=0.1", "er0.3": "p=0.3", "er0.5": "p=0.5"}


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    ax.axhline(0, color=MUTED, lw=0.8)


def load(exp, levels=None):
    frames, bad = [], []
    for f in sorted((ROOT / "results" / "raw" / exp).glob("*/*.csv.gz")):
        if levels and f.parent.name not in levels:
            continue
        try:
            frames.append(pd.read_csv(f, low_memory=False))
        except Exception:          # file still being written by a running shard
            bad.append(f.name)
    if bad:
        print(f"skipped {len(bad)} unreadable (in-progress) files")
    if not frames:
        raise SystemExit("no runs found")
    return pd.concat(frames, ignore_index=True)


def per_run(df):
    df = df.copy()
    if "above_threshold" not in df:
        df["above_threshold"] = np.nan
    df["useful"] = np.where(df.level.str.startswith(("B", "C")), df.above_threshold.fillna(0), df.success)
    g = df.groupby(["level", "series", "n", "seed", "epoch"])
    runs = g.agg(T=("success", lambda s: 100 * s.mean()), U=("useful", lambda s: 100 * s.mean()),
                 n_req=("success", "size"), n_elig=("eligible", "sum"),
                 n_attackers=("n_attackers", "first")).reset_index()
    el = df[df.eligible == 1].groupby(["level", "series", "n", "seed", "epoch"]).success.mean().mul(100)
    ne = df[df.eligible == 0].groupby(["level", "series", "n", "seed", "epoch"]).success.mean().mul(100)
    runs = runs.join(el.rename("T_elig"), on=["level", "series", "n", "seed", "epoch"])
    runs = runs.join(ne.rename("T_nonelig"), on=["level", "series", "n", "seed", "epoch"])
    if "del_F_phi_plus" in df:
        f = df[df.success == 1].groupby(["level", "series", "n", "seed", "epoch"]).del_F_phi_plus.mean()
        runs = runs.join(f.rename("F_mean"), on=["level", "series", "n", "seed", "epoch"])
    return runs


def paired(runs):
    key = ["level", "series", "n", "seed"]
    b = runs[runs.epoch == "baseline"].set_index(key)
    a = runs[runs.epoch == "attack"].set_index(key)
    p = pd.DataFrame({"Tp": b["T"], "Ta": a["T"], "Up": b["U"], "Ua": a["U"],
                      "Tp_elig": b["T_elig"], "Ta_elig": a["T_elig"],
                      "Tp_nonelig": b["T_nonelig"], "Ta_nonelig": a["T_nonelig"],
                      "n_elig": b["n_elig"], "n_attackers": b["n_attackers"]})
    p["Ts"] = p.Tp - p.Ta
    p["Us"] = p.Up - p.Ua
    p["Ts_elig"] = p.Tp_elig - p.Ta_elig
    p["Ts_nonelig"] = p.Tp_nonelig - p.Ta_nonelig
    return p.reset_index()


def ci95(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    if len(x) < 2:
        return np.nan, np.nan, np.nan
    m = x.mean()
    h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return m, m - h, m + h


def summarize(p):
    rows = []
    for (lvl, s, n), g in p.groupby(["level", "series", "n"]):
        m, lo, hi = ci95(g.Ts)
        me, loe, hie = ci95(g.Ts_elig)
        mu, lou, hiu = ci95(g.Us)
        mn, lon, hin = ci95(g.Ts_nonelig)
        w = stats.wilcoxon(g.Ts) if (g.Ts != 0).sum() >= 6 else None
        rows.append(dict(level=lvl, series=s, n=n, seeds=len(g), Tp=g.Tp.mean(), Ta=g.Ta.mean(),
                         Ts=m, Ts_lo=lo, Ts_hi=hi, Ts_sd=g.Ts.std(ddof=1), Ts_median=g.Ts.median(),
                         share_Ts_neg=(g.Ts < 0).mean(), wilcoxon_p=w.pvalue if w else np.nan,
                         Ts_elig=me, Ts_elig_lo=loe, Ts_elig_hi=hie, Ts_nonelig=mn, Ts_nonelig_lo=lon,
                         Ts_nonelig_hi=hin, Us=mu, Us_lo=lou, Us_hi=hiu,
                         elig_share=g.n_elig.mean() / 100.0, Up=g.Up.mean(), Ua=g.Ua.mean()))
    return pd.DataFrame(rows)


def unpaired_original(runs, n_runs=100):
    """The paper's estimator: mean over n_runs baseline runs minus mean over n_runs *other* attacked runs."""
    r = runs[runs.level == "A_orig"]
    rows = []
    for (s, n), g in r.groupby(["series", "n"]):
        seeds = sorted(g.seed.unique())
        if len(seeds) < 2 * n_runs:
            continue
        b = g[(g.epoch == "baseline") & g.seed.isin(seeds[:n_runs])]["T"]
        a = g[(g.epoch == "attack") & g.seed.isin(seeds[n_runs:2 * n_runs])]["T"]
        diff = b.mean() - a.mean()
        se = np.sqrt(b.var(ddof=1) / len(b) + a.var(ddof=1) / len(a))
        rows.append(dict(series=s, n=n, Ts_unpaired=diff, se=se, lo=diff - 1.96 * se, hi=diff + 1.96 * se))
    return pd.DataFrame(rows)


def fig_level(summary, level, out, col="Ts", ylabel="Ts (p.p.)"):
    sub = summary[summary.level == level]
    if sub.empty:
        return
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.2), sharey=False)
    for ax, (fam, title) in zip(axes, (("grid", "Grade"), ("ba", "Barabási–Albert"), ("er", "Erdős–Rényi"))):
        style(ax)
        for i, s in enumerate(FAMILY[fam]):
            d = sub[sub.series == s].sort_values("n")
            if d.empty:
                continue
            ax.fill_between(d.n, d[f"{col}_lo"], d[f"{col}_hi"], color=C[i], alpha=0.15, lw=0)
            ax.plot(d.n, d[col], color=C[i], lw=2, marker=MK[i], ms=5, label=SERIES_LABEL[s])
        ax.set_title(title, fontsize=10, color=INK, loc="left")
        ax.set_xlabel("número de nós", fontsize=9, color=MUTED)
        if fam != "grid":
            ax.legend(fontsize=8, frameon=False)
    axes[0].set_ylabel(ylabel, fontsize=9, color=MUTED)
    fig.suptitle(f"{LEVEL_LABEL.get(level, level)} — média pareada e IC 95 % (sementes por ponto: "
                 f"{int(sub.seeds.min())}–{int(sub.seeds.max())})", fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(out, dpi=160)
    plt.close(fig)


def fig_levels(summary, out, col="Ts", ylabel="Ts (p.p.)", only=("A_orig", "A_swap", "B", "B_crn", "C")):
    levels = [lv for lv in only if lv in set(summary.level)]
    series = ["grid", "ba1", "ba3", "ba5", "er0.1", "er0.3", "er0.5"]
    fig, axes = plt.subplots(2, 4, figsize=(12, 5.6), sharex=True)
    axes = axes.ravel()
    for ax, s in zip(axes, series):
        style(ax)
        for i, lv in enumerate(levels):
            d = summary[(summary.level == lv) & (summary.series == s)].sort_values("n")
            if d.empty:
                continue
            j = ("A_orig", "A_swap", "B", "B_crn", "C").index(lv)   # colour follows the level, not its rank
            ax.fill_between(d.n, d[f"{col}_lo"], d[f"{col}_hi"], color=C[j], alpha=0.12, lw=0)
            ax.plot(d.n, d[col], color=C[j], lw=1.8, marker=MK[j], ms=4, label=LEVEL_LABEL[lv])
        ax.set_title(SERIES_LABEL[s] if s == "grid" else f"{'BA' if s.startswith('ba') else 'ER'} {SERIES_LABEL[s]}",
                     fontsize=9, color=INK, loc="left")
    axes[-1].axis("off")
    h, lab = axes[0].get_legend_handles_labels()
    axes[-1].legend(h, lab, loc="center", fontsize=9, frameon=False)
    for ax in axes[4:7]:
        ax.set_xlabel("número de nós", fontsize=8, color=MUTED)
    for ax in (axes[0], axes[4]):
        ax.set_ylabel(ylabel, fontsize=8, color=MUTED)
    fig.tight_layout()
    fig.savefig(out, dpi=160)
    plt.close(fig)


def fig_conditional(summary, level, out):
    sub = summary[summary.level == level]
    if sub.empty:
        return
    series = ["grid", "ba3", "er0.3"]
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.2))
    for ax, s in zip(axes, series):
        style(ax)
        d = sub[sub.series == s].sort_values("n")
        for i, (col, lab) in enumerate((("Ts", "todas as requisições"), ("Ts_elig", "rota atravessa atacante do alvo"),
                                        ("Ts_nonelig", "demais requisições"))):
            ax.fill_between(d.n, d[f"{col}_lo"], d[f"{col}_hi"], color=C[i], alpha=0.15, lw=0)
            ax.plot(d.n, d[col], color=C[i], lw=2, marker=MK[i], ms=5, label=lab)
        ax.set_title(SERIES_LABEL[s] if s == "grid" else f"{'BA' if s.startswith('ba') else 'ER'} {SERIES_LABEL[s]}",
                     fontsize=10, color=INK, loc="left")
        ax.set_xlabel("número de nós", fontsize=9, color=MUTED)
    axes[0].set_ylabel("diferença de sucesso (p.p.)", fontsize=9, color=MUTED)
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=3, fontsize=8, frameon=False)
    fig.suptitle(f"{LEVEL_LABEL.get(level, level)} — efeito agregado × condicionado ao alvo (H4)", fontsize=10,
                 color=INK, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(out, dpi=160)
    plt.close(fig)


def fig_unpaired(u, summary, out):
    """A_orig: the paper's unpaired estimator vs the paired estimate on the same model."""
    if u.empty:
        return
    series = ["grid", "ba1", "ba3", "ba5", "er0.1", "er0.3", "er0.5"]
    fig, axes = plt.subplots(2, 4, figsize=(12, 5.6), sharex=True)
    axes = axes.ravel()
    for ax, s_ in zip(axes, series):
        style(ax)
        d = summary[(summary.level == "A_orig") & (summary.series == s_)].sort_values("n")
        e = u[u.series == s_].sort_values("n")
        ax.fill_between(d.n, d.Ts_lo, d.Ts_hi, color=C[0], alpha=0.15, lw=0)
        ax.plot(d.n, d.Ts, color=C[0], lw=1.8, marker=MK[0], ms=4, label="pareado (este trabalho), IC 95 %")
        ax.errorbar(e.n + 1.5, e.Ts_unpaired, yerr=1.96 * e.se, color=C[1], marker=MK[1], ms=4, lw=1.2,
                    capsize=2, label="não pareado (desenho do artigo), ±1.96 EP")
        ax.set_title(SERIES_LABEL[s_] if s_ == "grid" else f"{'BA' if s_.startswith('ba') else 'ER'} {SERIES_LABEL[s_]}",
                     fontsize=9, color=INK, loc="left")
    axes[-1].axis("off")
    h, lab = axes[0].get_legend_handles_labels()
    axes[-1].legend(h, lab, loc="center", fontsize=9, frameon=False)
    for ax in axes[4:7]:
        ax.set_xlabel("número de nós", fontsize=8, color=MUTED)
    for ax in (axes[0], axes[4]):
        ax.set_ylabel("Ts (p.p.)", fontsize=8, color=MUTED)
    fig.suptitle("A-orig: mesmo modelo, dois estimadores de Ts", fontsize=10, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(out, dpi=160)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", default="replication")
    ap.add_argument("--levels", nargs="*", default=None)
    args = ap.parse_args()
    df = load(args.exp, args.levels)
    runs = per_run(df)
    p = paired(runs)
    s = summarize(p)
    proc = ROOT / "results" / "processed"
    proc.mkdir(parents=True, exist_ok=True)
    runs.to_csv(proc / f"{args.exp}_runs.csv", index=False)
    p.to_csv(proc / f"{args.exp}_paired.csv", index=False)
    s.to_csv(proc / f"{args.exp}_summary.csv", index=False)
    u = unpaired_original(runs)
    u.to_csv(proc / f"{args.exp}_unpaired_original_design.csv", index=False)
    figs = ROOT / "results" / "figures"
    figs.mkdir(parents=True, exist_ok=True)
    for lv in s.level.unique():
        fig_level(s, lv, figs / f"{args.exp}_Ts_{lv}.png")
        fig_conditional(s, lv, figs / f"{args.exp}_conditional_{lv}.png")
        if lv in ("B", "C"):
            fig_level(s, lv, figs / f"{args.exp}_Us_{lv}.png", col="Us",
                      ylabel="Δ entregas com F ≥ 0.5 (p.p.)")
    fig_levels(s, figs / f"{args.exp}_levels.png", only=("A_orig", "A_swap", "B_crn", "C"))
    fig_levels(s, figs / f"{args.exp}_pairing_B_vs_Bcrn.png", only=("B", "B_crn"))
    fig_unpaired(u, s, figs / f"{args.exp}_unpaired_vs_paired.png")
    with pd.option_context("display.width", 200, "display.max_rows", 400):
        print(s[["level", "series", "n", "seeds", "Tp", "Ta", "Ts", "Ts_lo", "Ts_hi", "share_Ts_neg",
                 "Ts_elig", "elig_share"]].round(2).to_string())


if __name__ == "__main__":
    main()
