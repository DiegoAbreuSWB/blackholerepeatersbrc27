"""Figures of the SBRC paper, generated from the analysis outputs (vector PDF, sized for the SBC single column).

    python scripts/sbrc/figures.py --analysis results/sbrc/final/analysis --out paper/sbrc/figures

* ``r1r2.pdf``        R1/R2 topology: shortest routes of S (tie), the separating routes, the hub H (no alternative);
* ``detection.pdf``   detection (episodes with >= 1 action) by NV failure level, per observation source, low and high
                      exposure, abort and op (targeted), with seed-bootstrap intervals; false alarms per clean hour;
* ``timeline.pdf``    one representative episode (criterion: high-exposure targeted abort, p_f = 0.1, mitigated, time to
                      mitigation closest to the median of those episodes; lowest seed on ties): statistics / threshold,
                      alarm, localization, rule installation, protected requests, malicious actions in both paired arms;
* ``mitigation.pdf``  cumulative probability of effective mitigation since the first action (denominator: every
                      episode with an action), per NV level, with the oracle; protected-flow service in the paired arms.

Palette (validated with the dataviz validator, light surface): categorical #2a78d6 #eb6834 #1baf7a #eda100 (aqua and
yellow carry direct labels / markers); ordinal NV levels #86b6ef #3987e5 #1c5cab #0d366b. Text in neutral ink.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import networkx as nx  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbrc_lib as L  # noqa: E402

PS = L.PS
INK, INK2, GRID = "#0b0b0b", "#52514e", "#d9d8d4"
CAT = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]
ORD = ["#86b6ef", "#3987e5", "#1c5cab", "#0d366b"]
MARK = ["o", "s", "^", "D", "v"]
VIEW_LABEL = {"e2e": "fim a fim", "rep": "relatos", "qnt": "QNT (paridades)", "full": "completa (união)",
              "norep": "sem relatos", "route_parity": "paridade por rota"}
PF = [0.0, 0.1, 0.2, 0.3]

plt.rcParams.update({"font.family": "sans-serif", "font.size": 7.5, "axes.titlesize": 7.5, "axes.labelsize": 7.5,
                     "legend.fontsize": 6.8, "xtick.labelsize": 6.8, "ytick.labelsize": 6.8, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
                     "pdf.fonttype": 42, "figure.dpi": 200})


def _grid(ax):
    ax.yaxis.grid(True, color=GRID, lw=0.5)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------------------------
def fig_r1r2(out: Path):
    from qra.framework import topologies as T
    g = T.r1r2_graph()
    pos = {0: (0, 0), 1: (1.2, 0.45), 2: (2.4, 0.45), 3: (3.6, 0), 4: (4.6, 0.6), 5: (4.8, 0), 6: (4.6, -0.6),
           7: (2.0, 1.35), 8: (3.0, 1.1), 9: (1.0, -0.8), 10: (2.2, -0.75), 11: (0.9, 1.4)}
    lab = {0: "S", 1: "R1", 2: "R2", 3: "H"}
    fig, ax = plt.subplots(figsize=(3.3, 1.85))
    nx.draw_networkx_edges(g, pos, ax=ax, edge_color=GRID, width=1.0)

    def path(p, color, style, w, off=0.0):
        for a, b in zip(p, p[1:]):
            (x1, y1), (x2, y2) = pos[a], pos[b]
            ax.plot([x1, x2], [y1 + off, y2 + off], color=color, ls=style, lw=w, solid_capstyle="round", zorder=2)

    path([0, 1, 2, 3], INK, "-", 2.2)
    path([0, 1, 7, 8, 3], CAT[0], "--", 1.4)
    path([0, 9, 10, 2, 3], CAT[1], "--", 1.4)
    for v, (x, y) in pos.items():
        role = v in lab
        ax.scatter([x], [y], s=150 if role else 70, color="white", edgecolors=INK if role else INK2, linewidths=0.9,
                   zorder=3)
        ax.text(x, y, lab.get(v, str(v)), ha="center", va="center", fontsize=6.5 if role else 5.5, zorder=4,
                color=INK)
    ax.text(1.8, 0.62, "rotas mínimas: R1 e R2 sempre juntos (empate)", fontsize=5.6, color=INK, ha="center")
    ax.text(2.55, 1.52, "só R1", fontsize=5.6, color=CAT[0], ha="center")
    ax.text(1.6, -1.0, "só R2", fontsize=5.6, color=CAT[1], ha="center")
    ax.text(4.75, -0.95, "destinos 4, 5, 6: só via H\n(atacante em H: sem alternativa)", fontsize=5.4, color=INK2,
            ha="center")
    ax.set_xlim(-0.3, 5.2)
    ax.set_ylim(-1.25, 1.75)
    ax.axis("off")
    fig.tight_layout(pad=0.1)
    fig.savefig(out / "r1r2.pdf")
    plt.close(fig)


# ---------------------------------------------------------------------------------------------
def fig_detection(an: Path, out: Path):
    det = pd.read_csv(an / "detection.csv")
    fa = pd.read_csv(an / "fa.csv")
    views = ["e2e", "rep", "qnt", "full"]
    fig, axes = plt.subplots(1, 5, figsize=(6.3, 1.9), gridspec_kw=dict(width_ratios=[1, 1, 1, 1, 0.9]))
    panels = [("low", "abort", "baixa exp., abort"), ("low", "op", "baixa exp., op"),
              ("diag", "abort", "alta exp., abort"), ("diag", "op", "alta exp., op")]
    for ax, (exp, var, title) in zip(axes, panels):
        d = det[(det.exposure == exp) & (det.variant == var) & (det.target == "T")]
        for i, v in enumerate(views):
            dv = d[d.view == v].sort_values("p_fail")
            if not len(dv):
                continue
            x = dv.p_fail.to_numpy() + (i - 1.5) * 0.012
            ax.errorbar(x, dv.det, yerr=[dv.det - dv.det_lo, dv.det_hi - dv.det], fmt=MARK[i] + "-", ms=3, lw=0.9,
                        elinewidth=0.6, capsize=0, color=CAT[i], label=VIEW_LABEL[v])
        n = int(d[d.view == "full"].n.min()) if len(d[d.view == "full"]) else 0
        ax.set_title(f"{title} (n={n}/nível)", pad=3)
        ax.set_ylim(-0.03, 1.03)
        ax.set_xticks(PF)
        ax.set_xticklabels(["0", ".1", ".2", ".3"])
        ax.set_xlabel("falha honesta $p_f$")
        _grid(ax)
    axes[0].set_ylabel("episódios detectados")
    for ax in axes[1:4]:
        ax.set_yticklabels([])
    ax = axes[4]
    f = fa[fa.view.isin(views)].copy()
    f["p_fail"] = f.group.str.extract(r"pfail([0-9.]+)").astype(float)
    f["exp"] = np.where(f.group.str.contains("via_attacker"), "diag", np.where(f.group.str.startswith("r1r2"), "r1r2",
                                                                               "low"))
    f = f[f.exp == "low"]
    for i, v in enumerate(views):
        fv = f[f.view == v].sort_values("p_fail")
        ax.plot(fv.p_fail + (i - 1.5) * 0.012, fv.fa_per_h, MARK[i], ms=3, color=CAT[i], lw=0)
    ax.axhline(1.0, color=INK2, lw=0.6, ls="--")
    ax.text(0.31, 1.05, "meta", fontsize=5.6, color=INK2, ha="right", va="bottom")
    ax.set_title("falso alarme/h limpa\n(baixa exp., teste)", pad=3)
    ax.set_xticks(PF)
    ax.set_xticklabels(["0", ".1", ".2", ".3"])
    ax.set_xlabel("$p_f$")
    _grid(ax)
    h, lbl = axes[0].get_legend_handles_labels()
    fig.legend(h, lbl, loc="lower center", ncol=4, frameon=False, bbox_to_anchor=(0.45, -0.04))
    fig.tight_layout(rect=(0, 0.1, 1, 1), pad=0.3, w_pad=0.6)
    fig.savefig(out / "detection.pdf")
    plt.close(fig)


# ---------------------------------------------------------------------------------------------
def pick_episode(mit: pd.DataFrame):
    m = mit[(mit.exposure == "diag") & (mit.variant == "abort") & (mit.target == "T") & (mit["mode"] == "respond")
            & (mit.p_fail == 0.1) & mit.mitigated & (mit.view == "full") & (mit.channel == "nominal")
            & (mit.report_policy == "honest")]
    if not len(m):
        return None
    med = m.mitig_delay_s.median()
    return m.assign(dist=(m.mitig_delay_s - med).abs()).sort_values(["dist", "seed"]).iloc[0]


def fig_timeline(an: Path, out: Path):
    mit = pd.read_pickle(an / "mitigation_episodes.pkl")
    ix = pd.read_pickle(an / "scenarios.pkl")
    x = pick_episode(mit)
    if x is None:
        return None
    resp = ix[ix.sid == x.sid].iloc[0]
    twin = ix[(ix.twin == resp.twin) & (ix["mode"] == "monitor")].iloc[0]
    ep = pd.read_parquet(Path(resp.dir) / "epochs.parquet")
    thr = json.loads(resp.thresholds)
    rq_r = pd.read_parquet(Path(resp.dir) / "requests.parquet")
    rq_m = pd.read_parquet(Path(twin.dir) / "requests.parquet")
    F_r = rq_r[L.protected_mask(rq_r, resp)]
    F_m = rq_m[L.protected_mask(rq_m, resp)]
    t0 = 0
    s = lambda t: (np.asarray(t, float) - t0) / PS  # noqa: E731
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.3, 2.5), sharex=True, gridspec_kw=dict(height_ratios=[1.1, 1]))
    for i, st in enumerate(("report", "outcome", "parity")):
        a1.plot(s(ep.t_ps), ep[f"stat_{st}"] / thr[st], color=CAT[i], lw=0.9,
                label={"report": "relatos", "outcome": "desfechos", "parity": "paridades"}[st])
    a1.axhline(1, color=INK2, lw=0.6, ls="--")
    a1.set_ylabel("GLR / limiar")
    a1.legend(loc="upper right", frameon=False, ncol=3)
    _grid(a1)
    for a in (a1, a2):
        a.axvspan(s(resp.t_on), s(resp.t_off), color="#f0efec", zorder=0)
    ev = [("1ª ação", x.t_first_action), ("alerta", x.t_alarm_ep), ("localização", x.t_loc_correct),
          ("regra instalada", x.t_rule_install), ("1ª protegida", x.t_protected)]
    for k, (lbl, t) in enumerate(ev):
        if pd.notna(t):
            for a in (a1, a2):
                a.axvline(s(t), color=INK, lw=0.6, ls=":")
            a1.text(s(t), a1.get_ylim()[1] * (0.98 - 0.13 * (k % 2)), " " + lbl, fontsize=5.6, va="top", color=INK)
    lanes = {"sem resposta": (F_m, 1.0), "com resposta": (F_r, 0.0)}
    for name, (F, y) in lanes.items():
        hit = F[F.triggered > 0]
        ok = F[(F.triggered == 0)]
        a2.scatter(s(ok.t_issue), np.full(len(ok), y), s=6, marker="|", color=INK2, lw=0.6)
        a2.scatter(s(hit.t_issue), np.full(len(hit), y), s=14, marker="x", color=CAT[1], lw=0.9)
        if name == "com resposta":
            rr = F[F.rerouted.astype(bool)]
            a2.scatter(s(rr.t_issue), np.full(len(rr), y - 0.25), s=6, marker="|", color=CAT[0], lw=0.8)
    a2.set_yticks([1.0, 0.0, -0.25])
    a2.set_yticklabels(["sem resposta", "com resposta", "desviadas"])
    a2.set_ylim(-0.5, 1.4)
    a2.set_xlabel("tempo simulado (s); faixa cinza = ataque ativo; x laranja = requisição do fluxo protegido sabotada")
    fig.tight_layout(pad=0.3, h_pad=0.4)
    fig.savefig(out / "timeline.pdf")
    plt.close(fig)
    return dict(sid=x.sid, seed=int(x.seed), delay_s=float(x.mitig_delay_s))


# ---------------------------------------------------------------------------------------------
def fig_mitigation(an: Path, out: Path):
    cur = pd.read_csv(an / "mitigation_curve.csv")
    srv = pd.read_csv(an / "service.csv")
    base = (cur.view == "full") & (cur.channel == "nominal") & (cur.report_policy == "honest") & (cur.target == "T")
    fig, axes = plt.subplots(1, 4, figsize=(6.3, 1.95), gridspec_kw=dict(width_ratios=[1, 1, 1, 1.15]))
    panels = [("diag", "abort", "alta exp., abort"), ("diag", "op", "alta exp., op"), ("low", "abort", "baixa exp., abort")]
    for ax, (exp, var, title) in zip(axes, panels):
        for i, pf in enumerate(PF):
            c = cur[base & (cur.exposure == exp) & (cur.variant == var) & (cur.p_fail == pf) & (cur["mode"] == "respond")
                    & cur.diagnose]
            if len(c):
                ax.step(c.tau_s, c.p, where="post", color=ORD[i], lw=1.0, label=f"$p_f$={pf:g}")
        o = cur[base & (cur.exposure == exp) & (cur.variant == var) & (cur["mode"] == "oracle")]
        if len(o):
            oo = o.groupby("tau_s").p.mean()
            ax.step(oo.index, oo.values, where="post", color=INK2, lw=0.8, ls="--", label="oráculo (média)")
        n = int(cur[base & (cur.exposure == exp) & (cur.variant == var) & (cur["mode"] == "respond")].n.max()) \
            if len(cur[base & (cur.exposure == exp) & (cur.variant == var)]) else 0
        ax.set_title(f"{title} (n={n}/nível)", pad=3)
        ax.set_ylim(-0.02, 1.02)
        ax.set_xlim(0, 240)
        ax.set_xlabel("s desde a 1ª ação")
        _grid(ax)
    axes[0].set_ylabel("P(mitigado até $\\tau$)")
    for ax in axes[1:3]:
        ax.set_yticklabels([])
    h, lbl = axes[0].get_legend_handles_labels()
    ax = axes[3]
    sv = srv[(srv.exposure == "diag") & (srv.variant == "abort") & (srv.target == "T") & (srv["mode"] == "respond")
             & (srv.view == "full") & (srv.channel == "nominal") & (srv.report_policy == "honest") & srv.diagnose]
    sv = sv.sort_values("p_fail")
    w = 0.022
    for j, (col, lbl, colr) in enumerate((("mon_avail_rate", "sem resposta", CAT[1]), ("resp_avail_rate", "com resposta",
                                                                                        CAT[0]),
                                          ("clean_avail_rate", "gêmeo limpo", CAT[2]))):
        if col not in sv:
            continue
        ax.bar(sv.p_fail + (j - 1) * w, sv[col], width=w * 0.9, color=colr, label=lbl)
    ax.set_xticks(PF)
    ax.set_xticklabels(["0", ".1", ".2", ".3"])
    ax.set_xlabel("$p_f$")
    ax.set_ylim(0, 1)
    ax.set_title("fluxo protegido, abort, alta exp.:\npares disponíveis/requisição", pad=3)
    ax.legend(frameon=False, loc="lower left", fontsize=5.8)
    _grid(ax)
    fig.legend(h, lbl, loc="lower center", ncol=5, frameon=False, bbox_to_anchor=(0.38, -0.04))
    fig.tight_layout(rect=(0, 0.1, 1, 1), pad=0.3, w_pad=0.6)
    fig.savefig(out / "mitigation.pdf")
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    an, out = Path(args.analysis), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    fig_r1r2(out)
    fig_detection(an, out)
    info = fig_timeline(an, out)
    fig_mitigation(an, out)
    (an / "figure_choices.json").write_text(json.dumps(dict(timeline=info), indent=1), encoding="utf-8")
    print("figures written:", sorted(p.name for p in out.glob("*.pdf")), "timeline episode:", info)
    return 0


if __name__ == "__main__":
    sys.exit(main())
