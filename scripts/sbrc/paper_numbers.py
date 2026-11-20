"""Numbers of the SBRC manuscript, generated from the versioned results (never typed by hand).

    python scripts/sbrc/paper_numbers.py --analysis results/sbrc/final/analysis --out paper/sbrc/generated/numbers.tex
        [--check paper/sbrc/main.tex]

Writes ``\\res{key}`` macros (Portuguese number format: decimal comma, ``\\,\\%``). ``--check`` lists keys used in the
manuscript (main.tex and the files it \\input's) that are missing, and exits non-zero if any is missing.
Keys: see :func:`build`.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]


def read_csv(path, columns=("view", "group", "fa_per_h", "clean_h")) -> pd.DataFrame:
    """CSV of the analysis, or an empty frame with the expected columns when a table has no rows."""
    try:
        return pd.read_csv(path)
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=list(columns))


def pct(x, nd=0) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "---"
    return f"{100 * x:.{nd}f}".replace(".", ",") + "\\,\\%"


def num(x, nd=1) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "---"
    if np.isinf(x):
        return "$\\infty$"
    return f"{x:.{nd}f}".replace(".", ",")


def ci(lo, hi) -> str:
    return f"[{pct(lo).replace(chr(92) + ',' + chr(92) + '%', '')}; {pct(hi)}]" if not (np.isnan(lo) or np.isnan(hi)) else ""


def sfx(r) -> str:
    """Key suffix of a non-default setting (budget 0.5, suppressed reports, perturbed channel)."""
    out = ""
    if "budget" in r and not pd.isna(r["budget"]) and abs(float(r["budget"]) - 0.2) > 1e-9:
        out += f"-b{int(round(100 * float(r['budget']))):02d}"
    if "report_policy" in r and r["report_policy"] == "suppress":
        out += "-supp"
    if "channel" in r and not pd.isna(r["channel"]) and r["channel"] != "nominal":
        out += "-" + str(r["channel"])
    return out


def pf(x) -> str:
    return f"pf{int(round(10 * float(x)))}"


def frac(k, n) -> str:
    return f"{int(k)}/{int(n)}"


def build(an: Path, thresholds: Path | None = None) -> dict:
    R: dict = {}
    # ---- pilot and profile
    topo = pd.read_csv(ROOT / "results/sbrc/pilot/report/topology.csv")
    alt = topo.groupby("family").frac_with_alternative.mean()
    R["pilot/alt/ba"] = pct(alt["ba"], 1)
    R["pilot/alt/grid"] = pct(alt["grid"], 0)
    rt = pd.read_csv(ROOT / "results/sbrc/pilot/report/runtime.csv")
    R["pilot/costratio"] = num(rt[rt.family == "grid"]["mean"].mean() / rt[rt.family == "ba"]["mean"].mean(), 0)
    nv = pd.read_csv(ROOT / "results/sbrc/nv_chain/nv_chain.csv")
    two = nv[nv.links == 2]
    R["nv/link_F"] = num(nv.link_label_F.mean(), 2)
    R["nv/rate"] = f"{num(nv.elementary_rate_hz.min(), 0)}--{num(nv.elementary_rate_hz.max(), 0)}~Hz"
    R["nv/swap_F"] = f"{num(two.delivered_F_mean.min(), 2)}--{num(two.delivered_F_mean.max(), 2)}"
    # ---- design
    ix = pd.read_pickle(an / "scenarios.pkl")
    R["design/total"] = f"{len(ix):,}".replace(",", ".")
    R["design/total_en"] = f"{len(ix):,}"
    R["design/total_frozen"] = f"{int((ix.campaign != 'sbrc_final_r1r2_tie').sum()):,}".replace(",", ".")
    R["design/total_tie"] = str(int((ix.campaign == "sbrc_final_r1r2_tie").sum()))
    n_cal = len(list((ROOT / "results/sbrc/final/calib").glob("scenario=*/scenario.json")))
    R["design/calib_n"] = str(n_cal)
    R["design/all_en"] = f"{len(ix) + n_cal:,}"
    R["design/all"] = f"{len(ix) + n_cal:,}".replace(",", ".")
    R["design/seeds_core"] = str(ix[ix.campaign == "sbrc_final_core"].seed.nunique())
    thr = json.loads((thresholds or an.parent / "thresholds.json").read_text(encoding="utf-8"))
    hours = [m["clean_h"] for m in thr["_meta"]["groups"].values()]
    R["design/calib_h"] = num(min(hours), 1)
    R["design/calib_h_ba"] = num(min(m["clean_h"] for g, m in thr["_meta"]["groups"].items() if g.startswith("ba|")), 1)
    R["design/calib_h_r1r2"] = num(min(m["clean_h"] for g, m in thr["_meta"]["groups"].items() if g.startswith("r1r2|")), 1)
    # calibrated thresholds quoted in the text (high exposure, p_f = 0.1, budgets 0.2 and 0.5)
    for tag, grp in (("b20", "ba|pfail0.10|share0.3333_via_attacker"), ("b50", "ba|pfail0.10|share0.3333_via_attacker_b0.50")):
        for view in ("full", "qnt"):
            t = thr.get(f"{grp}|{view}", {})
            if "parity" in t:
                R[f"thr/diag/pf1/{tag}/{view}/parity"] = num(float(t["parity"]), 1)
    # ---- detection
    det = pd.read_csv(an / "detection.csv")
    for _, r in det.iterrows():
        k = f"{r.exposure}/{r.variant}/{r.target}/{r.view}{sfx(r)}/{pf(r.p_fail)}"
        R[f"det/{k}"] = pct(r.det)
        R[f"detci/{k}"] = ci(r.det_lo, r.det_hi)
        R[f"detn/{k}"] = str(int(r.n))
        if "loc_top1" in r and not pd.isna(r.get("loc_top1")):
            R[f"loc/{k}"] = pct(r.loc_top1)
            R[f"locwrong/{k}"] = pct(r.loc_wrong)
        if "delay_med_s" in r and not pd.isna(r.get("delay_med_s")):
            R[f"delay/{k}"] = num(r.delay_med_s, 0)
    fa = read_csv(an / "fa.csv")
    for _, r in fa.iterrows():
        R[f"fa/{r.group}/{r.view}"] = num(r.fa_per_h, 1)
    R["fa/max_low_full"] = num(fa[fa.group.str.contains("0.0833") & (fa.view == "full")].fa_per_h.max(), 1)
    R["fa/max_full"] = num(fa[fa.view == "full"].fa_per_h.max(), 1)
    R["fa/clean_h_test"] = num(fa[fa.view == "full"].clean_h.min(), 1)
    # ---- mitigation
    mit = pd.read_csv(an / "mitigation.csv")
    for _, r in mit.iterrows():
        vw = "" if r.view == "full" else "-" + r.view
        k = f"{r.exposure}/{r.variant}/{r.target}/{r['mode']}{'' if r.diagnose else '-nodiag'}{vw}{sfx(r)}/{pf(r.p_fail)}"
        R[f"mit/{k}"] = pct(r.mitigated)
        R[f"mitci/{k}"] = ci(r.mitigated_lo, r.mitigated_hi)
        R[f"mitn/{k}"] = str(int(r.n))
        R[f"mitmed/{k}"] = num(r.mitig_med_s, 0)
        R[f"mitwrong/{k}"] = pct(r.wrong_suspect)
    # conditional delay among mitigated episodes (the censored median is infinite when fewer than half are mitigated)
    ep = pd.read_pickle(an / "mitigation_episodes.pkl")
    ep = ep[ep.n_actions > 0]
    for key, g in ep.groupby(["exposure", "variant", "target", "mode", "diagnose", "view", "budget", "report_policy",
                              "channel", "p_fail"]):
        exp_, var, tgt, mode, diag, view, bud, rp, chan, p_ = key
        vw = "" if view == "full" else "-" + view
        k = f"{exp_}/{var}/{tgt}/{mode}{'' if diag else '-nodiag'}{vw}{sfx(dict(budget=bud, report_policy=rp, channel=chan))}/{pf(p_)}"
        m = g[g.mitigated]
        R[f"mitk/{k}"] = frac(len(m), len(g))
        R[f"mitcond/{k}"] = num(float(m.mitig_delay_s.median()), 0) if len(m) else "---"
        alarm = (g.t_alarm_ep - g.t_first_action) / 1e12
        R[f"alarmmed/{k}"] = num(float(alarm.median()), 0) if alarm.notna().any() else "---"
    # latency decomposition over the mitigated episodes of the nominal response arms (medians over episodes)
    l0 = ep[ep.mitigated & (ep["mode"] == "respond") & (ep.view == "full") & (ep.channel == "nominal")
            & (ep.report_policy == "honest") & (ep.budget == 0.2) & ep.diagnose]
    if len(l0):
        R["lat/n"] = str(len(l0))
        R["lat/install_ms"] = num(float(((l0.t_rule_install - l0.t_rule_cmd) / 1e9).median()), 1)
        R["lat/ack_ms"] = num(float(((l0.t_rule_ack - l0.t_rule_install) / 1e9).median()), 1)
        R["lat/first_use_s"] = num(float(((l0.t_protected - l0.t_rule_install) / 1e12).median()), 1)
        R["lat/alarm_s"] = num(float(((l0.t_alarm_ep - l0.t_first_action) / 1e12).median()), 0)
        R["lat/loc_s"] = num(float(((l0.t_rule_cmd - l0.t_alarm_ep) / 1e12).median()), 1)
        share = (l0.t_alarm_ep - l0.t_first_action) / (l0.t_protected - l0.t_first_action)
        R["lat/alarm_share"] = pct(float(share.median()), 0)
        R["lat/summary"] = (f"comando$\\to$instalação {R['lat/install_ms']}~ms, instalação$\\to$ACK {R['lat/ack_ms']}~ms, "
                            f"instalação$\\to$1ª requisição protegida {R['lat/first_use_s']}~s (medianas)")
    # malicious actions suffered by the protected flow: all episodes (full denominator), paired by twin
    ixa = pd.read_pickle(an / "scenarios.pkl")
    al = ixa[(ixa.kind == "attack") & (ixa.view == "full") & (ixa.budget == 0.2) & (ixa.report_policy == "honest")
             & (ixa.channel == "nominal")]
    al = al[al.diagnose | (al["mode"] == "monitor")]
    for (exp_, var, tgt, p_), g in al.groupby(["exposure", "variant", "target", "p_fail"]):
        mon = g[g["mode"] == "monitor"].set_index("twin").n_actions
        for mode in ("monitor", "respond", "oracle"):
            h = g[g["mode"] == mode]
            if not len(h):
                continue
            R[f"act/{exp_}/{var}/{tgt}/{mode}/{pf(p_)}"] = num(float(h.n_actions.median()), 0)
            if mode != "monitor" and len(mon):
                pair = h[h.twin.isin(mon.index)]
                tot = float(mon.loc[pair.twin].sum())
                if tot > 0:
                    R[f"actred/{exp_}/{var}/{tgt}/{mode}/{pf(p_)}"] = pct(1 - float(pair.n_actions.sum()) / tot, 0)
    # verification evidence against operation_success: X/Y verification pairs through the attacker while it is active
    opm = ixa[(ixa.kind == "attack") & (ixa.variant == "op") & (ixa["mode"] == "monitor") & (ixa.target == "T")
              & (ixa.channel == "nominal") & (ixa.report_policy == "honest")]
    for (exp_, bud), g in opm.groupby(["exposure", "budget"]):
        cnt, tot = [], []
        for _, x in g.iterrows():
            rq = pd.read_parquet(Path(x.dir) / "requests.parquet",
                                 columns=["t_issue", "designated", "basis", "verify_consumed", "path_crosses_attacker"])
            on = (rq.t_issue >= x.t_on) & (rq.t_issue < x.t_off) & rq.path_crosses_attacker.astype(bool)
            v = rq[on & rq.verify_consumed.astype(bool)]
            cnt.append(int(v.basis.isin(["XX", "YY"]).sum()))
            tot.append(int(on.sum()))
        tag = "" if abs(float(bud) - 0.2) < 1e-9 else f"-b{int(round(100 * float(bud))):02d}"
        R[f"qnt/{exp_}/op{tag}/xy_pairs"] = num(float(np.median(cnt)), 0)
        R[f"qnt/{exp_}/op{tag}/through"] = num(float(np.median(tot)), 0)
    # ---- false alarms aggregated over the NV levels (view full, clean test hours)
    full = fa[fa.view == "full"]
    # audit 2026-11-20: "low" is the BA uniform-destination arm only (the R1/R2 group, also "uniform", was counted
    # here in fc84c99: 4 alarms in 7.6 h and 5 groups instead of 3 in 6.6 h and 4 groups)
    sels = (("low", full.group.str.startswith("ba|") & full.group.str.contains("uniform", regex=False)),
            ("diag", full.group.str.contains("via_attacker", regex=False) & ~full.group.str.contains("_b0.50", regex=False)),
            ("r1r2", full.group.str.startswith("r1r2")))
    for exp_, sel in sels:
        g = full[sel]
        if len(g):
            R[f"fa/{exp_}/alarms"] = str(int(g.alarms.sum()))
            R[f"fa/{exp_}/hours"] = num(float(g.clean_h.sum()), 1)
            R[f"fa/{exp_}/rate"] = num(float(g.alarms.sum() / g.clean_h.sum()), 2)
            R[f"fa/{exp_}/over"] = str(int(g.over_budget.sum()))
            R[f"fa/{exp_}/groups"] = str(len(g))
            # exact Poisson 95 % intervals of the per-group rates (audit 2026-11-20)
            hi = [stats.chi2.ppf(0.975, 2 * int(k) + 2) / 2 / h for k, h in zip(g.alarms, g.clean_h)]
            lo = [stats.chi2.ppf(0.025, 2 * int(k)) / 2 / h if k > 0 else 0.0 for k, h in zip(g.alarms, g.clean_h)]
            R[f"fa/{exp_}/ci_hi_min"] = num(float(min(hi)), 1)
            R[f"fa/{exp_}/ci_hi_max"] = num(float(max(hi)), 1)
            R[f"fa/{exp_}/ci_lo_max"] = num(float(max(lo)), 1)
    # matched controls (U= and benign_avail): mean malicious/faulty actions relative to the targeted attack, low
    # exposure, monitor arm, all episodes (the matching equalizes planned first-attempt swaps, not retries)
    lowm = ixa[(ixa.exposure == "low") & (ixa["mode"] == "monitor") & (ixa.budget == 0.2)]
    mean_act = lowm.groupby(["variant", "target", "p_fail"]).n_actions.mean()
    for tag, (v, t) in (("ueq", ("abort", "U=")), ("bavail", ("benign_avail", "-"))):
        r = [mean_act[(v, t, p)] / mean_act[("abort", "T", p)] for p in sorted(lowm.p_fail.unique())]
        R[f"match/low/{tag}/min"] = pct(float(min(r)))
        R[f"match/low/{tag}/max"] = pct(float(max(r)))
    # ---- interventions (response arms)
    itv = read_csv(an / "interventions.csv", ("exposure", "p_fail", "condition", "budget", "channel", "view",
                                                "innocent_per_h"))
    if len(itv):
        if "report_policy" not in itv:
            itv["report_policy"] = "honest"
        base = itv[(itv.budget == 0.2) & (itv.channel == "nominal") & (itv.view == "full")
                   & (itv.report_policy == "honest")]
        for exp_, g in base.groupby("exposure"):
            for cond, h in g.groupby("condition"):
                R[f"itv/{exp_}/{cond}/innocent"] = str(int(h.innocent_rules.sum()))
                R[f"itv/{exp_}/{cond}/rules"] = str(int(h.rules.sum()))
                R[f"itv/{exp_}/{cond}/hours"] = num(float(h.hours.sum()), 1)
                R[f"itv/{exp_}/{cond}/runs"] = str(int(h.n.sum()))
                R[f"itv/{exp_}/{cond}/fracruns"] = pct(float((h.frac_runs_innocent * h.n).sum() / h.n.sum()), 0)
                if cond in ("none", "benign_avail", "benign_integ"):
                    R[f"itv/{exp_}/{cond}/perh"] = num(float(h.innocent_rules.sum() / h.hours.sum()), 1)
                if cond.startswith("benign"):
                    R[f"itv/{exp_}/{cond}/onfaulty"] = pct(float((h.frac_benign_rule_on_faulty * h.n).sum() / h.n.sum()), 0)
                rr = h[h.rerouted_requests > 0]
                R[f"itv/{exp_}/{cond}/extrahops"] = num(float(rr.extra_hops.mean()), 1) if len(rr) else "0"
        for _, r in itv.iterrows():
            R[f"itvx/{r.exposure}/{r.condition}/{r.view}{sfx(r)}/{pf(r.p_fail)}"] = f"{int(r.innocent_rules)}/{int(r.n)}"
    # ---- service of the protected flow (response vs. its monitor twin vs. the clean twin, same window)
    srv = read_csv(an / "service.csv", ("exposure",))
    for _, r in srv.iterrows():
        vw = "" if r.view == "full" else "-" + r.view
        k = f"{r.exposure}/{r.variant}/{r.target}/{r['mode']}{'' if r.diagnose else '-nodiag'}{vw}{sfx(r)}/{pf(r.p_fail)}"
        R[f"srvn/{k}"] = str(int(r.n))
        for tag in ("resp", "mon", "clean"):
            for q in ("avail", "good"):
                c = f"{tag}_{q}_rate"
                if c in r and not pd.isna(r[c]):
                    R[f"srv/{k}/{tag}_{q}"] = pct(r[c])
        for c in ("resp_hops_mean", "mon_hops_mean", "resp_F_mean", "clean_F_mean"):
            if c in r and not pd.isna(r[c]):
                R[f"srv/{k}/{c.replace('_mean', '')}"] = num(r[c], 2 if "F" in c else 1)
    # ---- attribution (attacks vs benign faults of matched magnitude, monitor, view full)
    att = read_csv(an / "attribution.csv", ("exposure",))
    for _, r in att.iterrows():
        k = f"{r.exposure}/{pf(r.p_fail)}/{r.arm}"
        R[f"attr/{k}/alarm"] = pct(r.alarm)
        R[f"attr/{k}/selective"] = pct(r.selective)
        R[f"attr/{k}/n"] = str(int(r.n))
    # ---- R1/R2
    r12 = read_csv(an / "r1r2.csv", ("attacker",))
    for _, r in r12.iterrows():
        vw = "" if r.get("view", "full") == "full" else "-" + r["view"]
        rp = "-supp" if r.get("report_policy", "honest") == "suppress" else ""
        k = f"{r.attacker}/{r.variant}/{r['mode']}{'' if r.diagnose else '-nodiag'}{vw}{rp}"
        for c in ("detected", "loc_correct", "loc_first_correct", "wrong_rule", "diagnosed", "mitigated", "no_route",
                  "first_covered"):
            if c in r and not pd.isna(r[c]):
                R[f"r1r2/{k}/{c}"] = pct(r[c])
                R[f"r1r2k/{k}/{c}"] = frac(round(r[c] * r.n), r.n)
        R[f"r1r2/{k}/n"] = str(int(r.n))
        for c, nd in (("diag_requests", 0), ("first_set_size", 1), ("loc_delay_med_s", 0), ("mitig_cond_s", 0)):
            if c in r and not pd.isna(r[c]):
                R[f"r1r2/{k}/{c}"] = num(float(r[c]), nd)
    r12v = read_csv(an / "r1r2_views.csv", ("attacker",))
    for _, r in r12v.iterrows():
        rp = "-supp" if r.get("report_policy", "honest") == "suppress" else ""
        k = f"{r.attacker}/{r.variant}{rp}/{r.view}"
        for c in ("ambiguous", "loc_top1", "detected", "loc_wrong", "covered"):
            if c in r and not pd.isna(r[c]):
                R[f"r1r2v/{k}/{c}"] = pct(r[c])
        R[f"r1r2v/{k}/set_size"] = num(float(r.set_size), 1) if not pd.isna(r.set_size) else "---"
        R[f"r1r2v/{k}/n"] = str(int(r.n))
    # ---- honest coin: observed swap failure rate per level
    coin = read_csv(an / "swap_coin.csv", ("exposure",))
    for _, r in coin.iterrows():
        R[f"coin/{r.exposure}/{pf(r.p_fail)}"] = num(float(r.observed_fail_rate), 3)
    # ---- timeline episode (figure 4)
    fc = an / "figure_choices.json"
    if fc.exists():
        info = json.loads(fc.read_text(encoding="utf-8")).get("timeline") or {}
        if info:
            e = ep[ep.sid == info["sid"]]
            if len(e):
                e = e.iloc[0]
                d = lambda t: num(float((t - e.t_first_action) / 1e12), 1)  # noqa: E731
                R["tl/seed"] = str(int(e.seed))
                R["tl/alarm"] = d(e.t_alarm_ep)
                R["tl/install"] = d(e.t_rule_install)
                R["tl/protected"] = d(e.t_protected)
                pool = ep[(ep.exposure == "diag") & (ep.variant == "abort") & (ep.target == "T")
                          & (ep["mode"] == "respond") & (ep.p_fail == 0.1) & ep.mitigated & (ep.view == "full")
                          & (ep.channel == "nominal") & (ep.report_policy == "honest") & (ep.budget == 0.2)]
                R["tl/n"] = str(len(pool))
    return R


def audit_keys(R: dict, an: Path, tb: Path) -> None:
    """Keys from the audit tables (audit 2026-11-20; scripts/sbrc/audit_qnt.py, audit_tables.py)."""
    ex = pd.read_csv(tb / "qnt_excursions.csv")
    for tag in ("b20", "b50"):
        e = ex[ex.group == tag].sort_values("peak", ascending=False)
        top = e.iloc[0]
        R[f"qnta/{tag}/seed"] = str(int(top.seed))
        R[f"qnta/{tag}/peak"] = num(float(top.peak), 1)
        R[f"qnta/{tag}/nref"] = str(int(top.n_ref))
        R[f"qnta/{tag}/refagree"] = pct(float(top.ref_agree))
        R[f"qnta/{tag}/t"] = num(float(top.t_s), 0)
        R[f"qnta/{tag}/refdis"] = num(float(top.ref_expected_disagree), 1)
        R[f"qnta/{tag}/truedis"] = num(float(top.true_expected_disagree), 1)
    R["qnta/peak/min"] = num(float(ex.peak.min()), 1)
    R["qnta/peak/max"] = num(float(ex.peak.max()), 1)
    R["qnta/glrtrue/min"] = num(float(ex.glr_true_ref.min()), 1)
    R["qnta/glrtrue/max"] = num(float(ex.glr_true_ref.max()), 1)
    cf = pd.read_csv(tb / "qnt_threshold_counterfactual.csv")
    for skip in (120, 180):
        x = cf[(cf.group == "b50") & (cf.k == 1) & (cf.skip_s == skip)]
        if len(x):
            R[f"qnta/cf/b50/skip{skip}"] = num(float(x.tau_parity.iloc[0]), 1)
    het = pd.read_csv(tb / "qnt_route_heterogeneity.csv")
    het = het[(het.group == "b50") & (het.n >= 30) & (het.hops >= 2)]
    R["qnta/het/maxdev"] = num(float((het.exp_agree - het.group_exp_agree).abs().max()), 3)
    rc = pd.read_csv(tb / "alcance_mitigacao.csv")
    u0 = rc[(rc.exposure == "low") & (rc.target == "U") & (rc.p_fail == 0.0) & (rc["mode"] == "respond")].iloc[0]
    R["reach/low/U/pf0/single"] = str(int(u0.primeira_regra_escopo_unico))
    R["reach/low/U/pf0/n"] = str(int(u0.N_com_acao))
    R["reach/low/U/pf0/cross"] = str(int(u0.req_F_apos_protecao_atravessam))
    R["reach/low/U/pf0/approved"] = str(int(u0.req_F_apos_protecao_atravessam + u0.req_F_apos_protecao_evitam))
    t3 = pd.read_csv(tb / "tabela3_reconciliacao.csv")
    pre = t3[(t3.exposure == "diag") & (t3.variant == "abort") & (t3.target == "T") & (t3.p_fail == 0.2)].iloc[0]
    R["t3/diag/pf2/pre"] = str(int(pre.resp_sem_acao_gemeo_com_acao))
    # service: largest change (percentage points) of the Table-4 rates when restricted to confirmed protection
    s1, s2 = pd.read_csv(an / "service.csv"), pd.read_csv(an / "service_confirmed.csv")
    k = ["exposure", "variant", "target", "p_fail", "mode", "diagnose", "view", "channel", "report_policy", "budget"]
    j = s1.merge(s2, on=k, suffixes=("", "_c"))
    j = j[(j["mode"] == "respond") & (j.view == "full") & (j.channel == "nominal") & j.diagnose
          & (j.report_policy == "honest") & (j.budget == 0.2) & (j.variant == "abort")
          & (((j.exposure == "diag") & (j.target == "T")) | ((j.exposure == "low") & j.target.isin(["T", "U"])))]
    cols = [f"{a}_{b}_rate" for a in ("resp", "mon", "clean") for b in ("avail", "good")]
    R["srv/confirmed/maxdiff"] = num(float(max((100 * (j[c] - j[c + "_c"]).abs()).max() for c in cols)), 0)


ROW_LABEL = {("low", "abort", "T"): "abort, com alvo", ("low", "abort", "U"): "abort, sem alvo",
             ("low", "abort", "U="): "abort, sem alvo equiparado", ("low", "op", "T"): "op, com alvo",
             ("low", "op", "U"): "op, sem alvo", ("low", "op", "U="): "op, sem alvo equiparado",
             ("diag", "abort", "T"): "abort, com alvo", ("diag", "op", "T"): "op, com alvo"}
BS = "\\"
NL = BS + BS


def _cellpct(x) -> str:
    return "---" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{100 * x:.0f}"


def table_main(an: Path, out: Path) -> None:
    """Compact main table: detection (view full, monitor) / mitigation before the end (respond) per NV level, low and
    high exposure; false alarms and innocent interventions per clean hour."""
    det = pd.read_csv(an / "detection.csv")
    mit = pd.read_csv(an / "mitigation.csv")
    fa = read_csv(an / "fa.csv")
    itv = read_csv(an / "interventions.csv", ("exposure", "p_fail", "condition", "budget", "channel", "view", "innocent_per_h"))
    det = det[(det.view == "full") & (det.budget == 0.2) & (det.report_policy == "honest")]
    mit = mit[(mit.view == "full") & (mit["mode"] == "respond") & (mit.channel == "nominal") & mit.diagnose
              & (mit.budget == 0.2) & (mit.report_policy == "honest")]
    pfs = [0.0, 0.1, 0.2, 0.3]
    head = " & ".join("$p_f=" + f"{pf:g}".replace(".", "{,}") + "$" for pf in pfs)
    lines = [BS + "begin{tabular}{@{}ll" + "c" * len(pfs) + "@{}}", BS + "toprule",
             "exposição & ataque & " + head + " " + NL, BS + "midrule"]
    for exp, name in (("low", "baixa"), ("diag", "alta")):
        rows = [k for k in ROW_LABEL if k[0] == exp]
        for i, k in enumerate(rows):
            cells = []
            for pf in pfs:
                d = det[(det.exposure == exp) & (det.variant == k[1]) & (det.target == k[2]) & (det.p_fail == pf)]
                m = mit[(mit.exposure == exp) & (mit.variant == k[1]) & (mit.target == k[2]) & (mit.p_fail == pf)]
                cells.append(_cellpct(d.det.iloc[0] if len(d) else np.nan) + " / "
                             + _cellpct(m.mitigated.iloc[0] if len(m) else np.nan))
            first = BS + "multirow{" + str(len(rows)) + "}{*}{" + name + "}" if i == 0 else ""
            lines.append(first + " & " + ROW_LABEL[k] + " & " + " & ".join(cells) + " " + NL)
        fa_row, iv_row = [], []
        for pf in pfs:
            f = fa[(fa.view == "full") & fa.group.str.contains(f"pfail{pf:.2f}", regex=False)
                   & (fa.group.str.contains("via_attacker", regex=False) == (exp == "diag"))
                   & ~fa.group.str.contains("_b0.50", regex=False) & ~fa.group.str.startswith("r1r2")]
            v = itv[(itv.exposure == exp) & (itv.p_fail == pf) & (itv.condition == "none") & (itv.budget == 0.2)
                    & (itv.channel == "nominal") & (itv.view == "full")
                    & ((itv.report_policy == "honest") if "report_policy" in itv else True)]
            # audit 2026-11-20: a dagger marks a rate above the 1/h target of the calibration
            dag = lambda x: num(x, 1) + ("$^\\dagger$" if x > 1.0 else "")  # noqa: E731
            fa_row.append(dag(f.fa_per_h.iloc[0]) if len(f) else "---")
            iv_row.append(dag(v.innocent_per_h.iloc[0]) if len(v) else "---")
        lines.append(" & falso alarme / h limpa & " + " & ".join(fa_row) + " " + NL)
        lines.append(" & regras indevidas / h limpa & " + " & ".join(iv_row) + " " + NL)
        lines.append(BS + ("midrule" if exp == "low" else "bottomrule"))
    lines.append(BS + "end{tabular}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("% generated by scripts/sbrc/paper_numbers.py -- do not edit\n" + "\n".join(lines) + "\n",
                   encoding="utf-8")


def table_service(an: Path, out: Path) -> None:
    """Service of the protected flow between the rule installation and the end of the attack, response arm vs. its
    paired monitor twin and the clean twin (same window): available pairs and good pairs (F > 0.5) per request; hops."""
    srv = read_csv(an / "service.csv", ("exposure",))
    if not len(srv):
        return
    srv = srv[(srv["mode"] == "respond") & (srv.view == "full") & (srv.channel == "nominal") & srv.diagnose
              & (srv.report_policy == "honest") & (srv.budget == 0.2)]
    rows = [("diag", "abort", "T", "alta, abort com alvo"), ("low", "abort", "T", "baixa, abort com alvo"),
            ("low", "abort", "U", "baixa, abort sem alvo")]
    lines = [BS + "begin{tabular}{@{}llrcccccc@{}}", BS + "toprule",
             " & & & " + BS + "multicolumn{3}{c}{disponíveis/req.} & " + BS + "multicolumn{3}{c}{bons/req.} " + NL,
             BS + "cmidrule(lr){4-6}" + BS + "cmidrule(lr){7-9}",
             "exposição, ataque & $p_f$ & $n$ & sem & com & limpo & sem & com & limpo " + NL, BS + "midrule"]
    for exp, var, tgt, name in rows:
        g = srv[(srv.exposure == exp) & (srv.variant == var) & (srv.target == tgt)].sort_values("p_fail")
        for i, (_, r) in enumerate(g.iterrows()):
            first = BS + "multirow{" + str(len(g)) + "}{*}{" + name + "}" if i == 0 else ""
            cells = [_cellpct(r[c]) for c in ("mon_avail_rate", "resp_avail_rate", "clean_avail_rate",
                                               "mon_good_rate", "resp_good_rate", "clean_good_rate")]
            # audit 2026-11-20: n = episodes that enter the rates (rule installed before t_off and >= 1 request of
            # the protected flow in the window); fc84c99 printed every episode with a rule (``n``)
            n_shown = int(r.n_req) if "n_req" in r and not pd.isna(r.n_req) else int(r.n)
            lines.append(f"{first} & {r.p_fail:g}".replace(".", "{,}") + f" & {n_shown} & " + " & ".join(cells) + " " + NL)
        lines.append(BS + "midrule" if (exp, var, tgt) != rows[-1][:3] else BS + "bottomrule")
    lines.append(BS + "end{tabular}")
    out.write_text("% generated by scripts/sbrc/paper_numbers.py -- do not edit\n" + "\n".join(lines) + "\n",
                   encoding="utf-8")


def write(R: dict, out: Path) -> None:
    lines = ["% generated by scripts/sbrc/paper_numbers.py -- do not edit", "\\makeatletter",
             "\\newcommand{\\res}[1]{\\ifcsname res@#1\\endcsname\\csname res@#1\\endcsname\\else\\textbf{??\\detokenize{#1}}\\fi}"]
    for k in sorted(R):
        lines.append(f"\\expandafter\\def\\csname res@{k}\\endcsname{{{R[k]}}}")
    lines.append("\\makeatother")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def used_keys(main: Path) -> set:
    text = main.read_text(encoding="utf-8")
    for inc in re.findall(r"\\input\{([^}]+)\}", text):
        p = (main.parent / inc).with_suffix(".tex")
        if p.exists() and "generated" not in inc:
            text += p.read_text(encoding="utf-8")
    text = re.sub(r"(?<!\\)%.*", "", text)
    return set(re.findall(r"\\res\{([^}]+)\}", text))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--check")
    ap.add_argument("--thresholds")
    ap.add_argument("--audit", help="audit tables dir (audit 2026-11-20): adds the qnta/, reach/, t3/ and srv/confirmed keys")
    args = ap.parse_args()
    R = build(Path(args.analysis), Path(args.thresholds) if args.thresholds else None)
    if args.audit:
        audit_keys(R, Path(args.analysis), Path(args.audit))
    write(R, Path(args.out))
    table_main(Path(args.analysis), Path(args.out).parent / "tab_main.tex")
    table_service(Path(args.analysis), Path(args.out).parent / "tab_service.tex")
    print(f"{len(R)} keys written to {args.out}")
    if args.check:
        missing = sorted(used_keys(Path(args.check)) - set(R))
        print("missing keys:", missing if missing else "none")
        return 1 if missing else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
