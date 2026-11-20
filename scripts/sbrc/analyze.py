"""Analysis of the SBRC campaign (docs/sbrc/02_protocol.md §6): tables under ``<out>``.

    python scripts/sbrc/analyze.py --roots results/sbrc/final/core results/sbrc/final/diag ... \
        --thresholds results/sbrc/final/thresholds.json --calib results/sbrc/final/calib --out results/sbrc/final/analysis
        [--workers 7] [--steps index,loop,views,tables]

Steps: ``index`` (scenarios.parquet), ``loop`` (closed_loop.parquet: one record per scenario), ``views`` (views.parquet:
offline replay of every view on every monitor run, plus the route-parity baseline), ``tables`` (CSV tables).
Every rate comes with its n and a seed-level bootstrap interval.
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
from types import SimpleNamespace
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbrc_lib as L  # noqa: E402

PS = L.PS
VIEWS = ("full", "norep", "e2e", "rep", "qnt")
CELL = ["exposure", "p_fail", "variant", "target", "budget", "report_policy"]


# ---------------------------------------------------------------------------------------------
# steps
# ---------------------------------------------------------------------------------------------
def _loop_one(row):
    row = SimpleNamespace(**row)
    try:
        return L.closed_loop(row)
    except Exception as e:  # noqa: BLE001
        return dict(sid=row.sid, error=repr(e))


def _views_one(args):
    row, thr_by_view = args
    row = SimpleNamespace(**row)
    out = []
    try:
        import qra.control.campaign as cp
        graph = cp.build(row.scenario)["graph"]
        for v in VIEWS:
            out.append(L.replay_view(row, v, thr_by_view[v], graph))
        # route-parity baseline series (detection only)
        from qra.control import detector
        d = Path(row.dir)
        ep = pd.read_parquet(d / "epochs.parquet")
        store = detector.replay(graph, cp.load_received(d / "received.parquet"))
        s = L.route_parity_series(store, ep.t_ps.to_numpy(np.int64), 60 * PS)
        out.append(dict(sid=row.sid, view="route", series=s.tolist(), t=ep.t_ps.astype(np.int64).tolist()))
    except Exception as e:  # noqa: BLE001
        out.append(dict(sid=row.sid, view="error", error=repr(e)))
    return out


def group_of(row) -> str:
    sc = row.scenario
    return L.cp.threshold_key(dict(sc, control=dict(sc["control"], view="*"))).rsplit("|", 1)[0]


def run_pool(fn, items, workers):
    if workers <= 1:
        return [fn(x) for x in items]
    with mp.get_context("spawn").Pool(workers) as pool:
        return pool.map(fn, items, chunksize=4)


# ---------------------------------------------------------------------------------------------
# tables
# ---------------------------------------------------------------------------------------------
def rate_table(df: pd.DataFrame, by: list, col: str, name: str) -> pd.DataFrame:
    rows = []
    for key, g in df.groupby(by, dropna=False):
        per_seed = g.groupby("seed")[col].mean()
        est, lo, hi = L.boot_ci(per_seed)
        rows.append(dict(zip(by, key if isinstance(key, tuple) else (key,)), n=int(g[col].notna().sum()),
                         **{name: est, f"{name}_lo": lo, f"{name}_hi": hi}))
    return pd.DataFrame(rows)


def censored_median(delays: np.ndarray) -> float:
    """Median with undetected/unmitigated = +inf; inf if fewer than half are finite."""
    d = np.sort(np.where(np.isnan(delays), np.inf, delays))
    if not len(d):
        return np.nan
    m = d[(len(d) - 1) // 2] if len(d) % 2 else 0.5 * (d[len(d) // 2 - 1] + d[len(d) // 2])
    return float(m)


def fa_table(ix: pd.DataFrame, views: pd.DataFrame, route_thr: dict) -> pd.DataFrame:
    clean = ix[(ix.condition == "none") & (ix["mode"] == "monitor")]
    v = views.merge(clean[["sid", "exposure", "p_fail", "family", "seed", "group"]], on="sid")
    rows = []
    for (grp, view), g in v.groupby(["group", "view"]):
        if view == "route":
            n = sum(L.rising_count(np.asarray(s), route_thr.get(grp, np.inf)) for s in g.series)
            hours = sum(len(s) for s in g.series) / 3600
        else:
            n = int(g.n_rises.sum())
            hours = g.clean_s.sum() / 3600
        per_seed = (g.n_rises if view != "route" else pd.Series(
            [L.rising_count(np.asarray(s), route_thr.get(grp, np.inf)) for s in g.series], index=g.index)) \
            / (g.clean_s if view != "route" else pd.Series([len(s) for s in g.series], index=g.index)) * 3600
        est, lo, hi = L.boot_ci(per_seed.groupby(g.seed).mean())
        rows.append(dict(group=grp, view=view, clean_h=hours, alarms=n, fa_per_h=n / hours if hours else np.nan,
                         fa_lo=lo, fa_hi=hi, over_budget=bool(hours and n / hours > 1.0)))
    return pd.DataFrame(rows)


def detection_tables(ix, views, route_thr):
    m = ix[(ix["mode"] == "monitor") & ix.kind.isin(["attack", "benign"])].drop(columns=["view"])
    v = views[views.view != "route"].merge(m, on="sid")
    v["has_action"] = v.n_actions > 0
    v["detected"] = v.t_detect.notna()
    v["delay_s"] = (v.t_detect - v.t_first_action) / PS
    v["loc_ok"] = v.loc_correct.fillna(False).astype(bool)
    v["loc_wrong"] = v.loc_node.notna() & ~v.loc_ok
    v["abstain"] = v.detected & v.loc_node.isna()
    act = v[v.has_action]
    det = rate_table(act, CELL + ["view"], "detected", "det")
    det_all = rate_table(v, CELL + ["view"], "detected", "det_all")[CELL + ["view", "det_all", "n"]].rename(
        columns={"n": "n_all"})
    med = act.groupby(CELL + ["view"]).delay_s.apply(lambda s: censored_median(s.to_numpy())).rename("delay_med_s")
    loc = rate_table(act, CELL + ["view"], "loc_ok", "loc_top1")
    wrong = rate_table(act, CELL + ["view"], "loc_wrong", "loc_wrong")[CELL + ["view", "loc_wrong"]]
    abst = rate_table(act[act.detected], CELL + ["view"], "abstain", "abstain_given_det")[
        CELL + ["view", "abstain_given_det"]]
    out = det.merge(det_all, on=CELL + ["view"]).merge(med.reset_index(), on=CELL + ["view"]) \
        .merge(loc[CELL + ["view", "loc_top1", "loc_top1_lo", "loc_top1_hi"]], on=CELL + ["view"]) \
        .merge(wrong, on=CELL + ["view"]).merge(abst, on=CELL + ["view"], how="left")
    # route-parity baseline: detection only
    r = views[views.view == "route"].merge(m, on="sid")
    rows = []
    for _, x in r.iterrows():
        thr = route_thr.get(x.group, np.inf)
        s = np.asarray(x.series) >= thr
        t = np.asarray(x.t)
        rise = t[np.r_[s[:1], s[1:] & ~s[:-1]]]
        ok = rise[(rise >= (x.t_first_action if pd.notna(x.t_first_action) else np.inf)) & (rise < x.t_off + 60 * PS)]
        rows.append(dict(sid=x.sid, detected=bool(len(ok)), **{c: x[c] for c in CELL + ["seed", "n_actions"]}))
    rb = pd.DataFrame(rows)
    if len(rb):
        rb = rate_table(rb[rb.n_actions > 0], CELL, "detected", "det").assign(view="route_parity")
        out = pd.concat([out, rb], ignore_index=True)
    return out, v


def mitigation_tables(ix, loop):
    r = ix[ix["mode"].isin(["respond", "oracle"]) & (ix.kind == "attack")].merge(loop, on="sid")
    r["has_action"] = r.n_actions > 0
    r["mitig_delay_s"] = (r.t_protected - r.t_first_action) / PS
    r["mitigated"] = r.t_protected.notna() & (r.t_protected < r.t_off)
    r["detected"] = r.t_alarm_ep.notna()
    r["wrong_suspect"] = r.n_rules_innocent > 0
    r["no_route"] = r.n_F_no_alternative > 0
    act = r[r.has_action]
    by = CELL + ["mode", "diagnose", "channel", "view"]
    t = rate_table(act, by, "mitigated", "mitigated")
    for col in ("detected", "wrong_suspect", "no_route"):
        t = t.merge(rate_table(act, by, col, col)[by + [col]], on=by)
    med = act.groupby(by).mitig_delay_s.apply(lambda s: censored_median(np.where(
        act.loc[s.index, "mitigated"], s, np.nan))).rename("mitig_med_s")
    t = t.merge(med.reset_index(), on=by)
    # latency decomposition (episodes that were mitigated)
    mm = act[act.mitigated]
    lat = mm.assign(alarm_s=(mm.t_alarm_ep - mm.t_first_action) / PS, loc_s=(mm.t_loc_correct - mm.t_alarm_ep) / PS,
                    cmd_s=(mm.t_rule_cmd - mm.t_loc_correct) / PS, install_ms=(mm.t_rule_install - mm.t_rule_cmd) / 1e9,
                    ack_ms=(mm.t_rule_ack - mm.t_rule_install) / 1e9,
                    first_use_s=(mm.t_protected - mm.t_rule_install) / PS) \
        .groupby(by)[["alarm_s", "loc_s", "cmd_s", "install_ms", "ack_ms", "first_use_s"]].median().reset_index()
    curve = []
    grid = np.arange(0, 241, 2.0)
    for key, g in act.groupby(by):
        d = np.where(g.mitigated, g.mitig_delay_s, np.inf)
        for tau in grid:
            curve.append(dict(zip(by, key), tau_s=tau, p=float(np.mean(d <= tau)), n=len(g)))
    return t, lat, pd.DataFrame(curve), r


def service_table(ix, loop):
    """Paired service of the protected flow: response arm vs its monitor twin, same windows."""
    resp = ix[(ix["mode"].isin(["respond", "oracle"])) & ix.kind.isin(["attack"])].merge(loop, on="sid")
    mon = ix[(ix["mode"] == "monitor")].set_index("twin")
    clean = ix[(ix["mode"] == "monitor") & (ix.condition == "none")]
    rows = []
    for _, x in resp.iterrows():
        if x.twin not in mon.index or pd.isna(x.t_rule_install):
            continue
        tw = mon.loc[x.twin]
        if isinstance(tw, pd.DataFrame):
            tw = tw.iloc[0]
        rq_r = pd.read_parquet(Path(x.dir) / "requests.parquet")
        rq_m = pd.read_parquet(Path(tw.dir) / "requests.parquet")
        lo, hi = max(x.t_rule_install, x.t_on), x.t_off
        if hi <= lo:
            continue
        s_r = L.service(rq_r, x, lo, hi)
        s_m = L.service(rq_m, x, lo, hi)
        # clean twin of the same seed and cell: same window, protected flow defined by the attacker position
        ct = clean[(clean.seed == x.seed) & (clean.exposure == x.exposure) & (clean.p_fail == x.p_fail)
                   & (clean.family == x.family)]
        s_c = L.service(pd.read_parquet(Path(ct.iloc[0].dir) / "requests.parquet"), x, lo, hi) if len(ct) else {}
        row = {c: x[c] for c in CELL + ["mode", "seed", "sid", "diagnose", "channel", "view"]}
        # audit 2026-11-20: whether the episode had an effectively protected request before t_off (protocol §6)
        row["has_action"] = bool(x.n_actions > 0)
        row["confirmed"] = bool(pd.notna(x.t_protected) and x.t_protected < x.t_off)
        for tag, s in (("resp", s_r), ("mon", s_m), ("clean", s_c)):
            for k, val in s.items():
                row[f"{tag}_{k}"] = val
        rows.append(row)
    df = pd.DataFrame(rows)
    if not len(df):
        return df, df
    for tag in ("resp", "mon", "clean"):
        if f"{tag}_n" in df:
            df[f"{tag}_avail_rate"] = df[f"{tag}_available"] / df[f"{tag}_n"].replace(0, np.nan)
            df[f"{tag}_good_rate"] = df[f"{tag}_good"] / df[f"{tag}_n"].replace(0, np.nan)
    df["d_avail"] = df.resp_avail_rate - df.mon_avail_rate
    df["d_good"] = df.resp_good_rate - df.mon_good_rate
    return df, service_summary(df)


def service_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Per-cell means (seed bootstrap) of the paired service rows. ``n`` = episodes with a rule installed before t_off;
    ``n_req`` = those with at least one request of the protected flow in the window (the rates are averaged over these:
    an episode with no request in the window has no rate); ``n_confirmed`` = those with a protected request."""
    summ = []
    by = CELL + ["mode", "diagnose", "channel", "view"]
    for key, g in df.groupby(by):
        r = dict(zip(by, key), n=len(g), n_req=int((g.resp_n > 0).sum()),
                 n_confirmed=int(g.confirmed.sum()) if "confirmed" in g else np.nan)
        for col in ("resp_avail_rate", "mon_avail_rate", "clean_avail_rate", "resp_good_rate", "mon_good_rate",
                    "clean_good_rate", "d_avail", "d_good", "resp_actions", "mon_actions", "resp_F_mean",
                    "mon_F_mean", "clean_F_mean", "resp_hops_mean", "mon_hops_mean"):
            if col in g:
                est, lo, hi = L.boot_ci(g.groupby("seed")[col].mean())
                r.update({col: est, f"{col}_lo": lo, f"{col}_hi": hi})
        summ.append(r)
    return pd.DataFrame(summ)


def intervention_table(ix, loop):
    r = ix[ix["mode"] == "respond"].merge(loop, on="sid")
    rows = []
    keys = ["exposure", "p_fail", "condition", "budget", "channel", "view", "report_policy"]
    for (exp, pf, cond, bud, chan, view, rp), g in r[r.kind.isin(["none", "benign"])].groupby(keys):
        hours = (g.horizon / PS).sum() / 3600
        on_faulty = (g.kind == "benign") & (g.n_rules > g.n_rules_innocent)
        rows.append(dict(exposure=exp, p_fail=pf, condition=cond, budget=bud, channel=chan, view=view, report_policy=rp,
                         n=len(g), hours=hours,
                         rules=int(g.n_rules.sum()), innocent_rules=int(g.n_rules_innocent.sum()),
                         innocent_per_h=g.n_rules_innocent.sum() / hours if hours else np.nan,
                         frac_runs_innocent=float((g.n_rules_innocent > 0).mean()),
                         frac_benign_rule_on_faulty=float(on_faulty.mean()) if cond != "none" else np.nan,
                         rerouted_requests=int(g.n_rerouted.sum()),
                         extra_hops=float(g.extra_hops_rerouted[g.n_rerouted > 0].mean()) if (g.n_rerouted > 0).any()
                         else 0.0))
    att = r[r.kind == "attack"]
    for (exp, pf, bud, chan, view, rp), g in att.groupby(["exposure", "p_fail", "budget", "channel", "view",
                                                         "report_policy"]):
        rows.append(dict(exposure=exp, p_fail=pf, condition="attack", budget=bud, channel=chan, view=view,
                         report_policy=rp, n=len(g),
                         hours=(g.horizon / PS).sum() / 3600,
                         rules=int(g.n_rules.sum()), innocent_rules=int(g.n_rules_innocent.sum()),
                         innocent_per_h=np.nan, frac_runs_innocent=float((g.n_rules_innocent > 0).mean()),
                         frac_benign_rule_on_faulty=np.nan, rerouted_requests=int(g.n_rerouted.sum()),
                         extra_hops=float(g.extra_hops_rerouted[g.n_rerouted > 0].mean()) if (g.n_rerouted > 0).any()
                         else 0.0))
    return pd.DataFrame(rows)


def attribution_table(vdet):
    """Alarm and selective attribution: attacks vs benign faults of matched magnitude (monitor, view full)."""
    f = vdet[(vdet.view == "full")]
    f = f.assign(alarm=f.detected, selective=f.loc_scope.notna() & (f.loc_scope != "all"),
                 kind2=np.where(f.kind == "benign", f.condition, f.variant + "/" + f.target))
    rows = []
    for (exp, pf, k2), g in f[f.has_action & (f.budget == 0.2) & (f.report_policy == "honest")].groupby(
            ["exposure", "p_fail", "kind2"]):
        a, alo, ahi = L.boot_ci(g.groupby("seed").alarm.mean())
        s, slo, shi = L.boot_ci(g.groupby("seed").selective.mean())
        rows.append(dict(exposure=exp, p_fail=pf, arm=k2, n=len(g), alarm=a, alarm_lo=alo, alarm_hi=ahi,
                         selective=s, selective_lo=slo, selective_hi=shi))
    return pd.DataFrame(rows)


def swap_coin(ix):
    rows = []
    for _, x in ix[(ix.condition == "none") & (ix["mode"] == "monitor")].iterrows():
        rq = pd.read_parquet(Path(x.dir) / "requests.parquet")
        rows.append(dict(exposure=x.exposure, p_fail=x.p_fail, swaps=int(rq.swaps.sum()),
                         natural_fail=int(rq.n_fail_natural.sum())))
    df = pd.DataFrame(rows)
    if not len(df):
        return df
    g = df.groupby(["exposure", "p_fail"])[["swaps", "natural_fail"]].sum().reset_index()
    g["observed_fail_rate"] = g.natural_fail / g.swaps
    return g


def r1r2_table(ix, loop, vdet):
    r = ix[ix.exposure == "r1r2"].merge(loop, on="sid")
    rows = []
    for (att, var, mode, diag, view, rp), g in r[r.kind == "attack"].groupby(["attacker", "variant", "mode", "diagnose", "view", "report_policy"]):
        act = g[g.n_actions > 0]
        rows.append(dict(attacker=att, variant=var, mode=mode, diagnose=diag, view=view, report_policy=rp, n=len(act),
                         detected=float(act.t_alarm_ep.notna().mean()) if len(act) else np.nan,
                         loc_correct=float(act.t_loc_correct.notna().mean()) if len(act) else np.nan,
                         loc_first_correct=float((act.loc_first_node == act.attacker).mean()) if len(act) else np.nan,
                         wrong_rule=float((act.n_rules_innocent > 0).mean()) if len(act) else np.nan,
                         diagnosed=float((act.n_diag > 0).mean()) if len(act) else np.nan,
                         diag_requests=float(act.n_diag_requests.mean()) if len(act) else np.nan,
                         mitigated=float((act.t_protected.notna() & (act.t_protected < act.t_off)).mean())
                         if len(act) else np.nan,
                         no_route=float((act.n_F_no_alternative > 0).mean()) if len(act) else np.nan,
                         first_set_size=float(act.first_set_size.mean()) if len(act) else np.nan,
                         first_covered=float(act.first_covered.mean()) if len(act) else np.nan,
                         loc_delay_med_s=censored_median(((act.t_loc_correct - act.t_first_action) / PS).to_numpy())
                         if len(act) else np.nan,
                         mitig_cond_s=float(((act.t_protected - act.t_first_action) / PS)[
                             act.t_protected.notna() & (act.t_protected < act.t_off)].median()) if len(act) else np.nan,
                         last_wait=",".join(sorted(set(map(str, act.last_wait_reason.dropna()))))))
    out = pd.DataFrame(rows)
    # per-view replay (monitor): suspects and ties
    vv = vdet[(vdet.exposure == "r1r2") & vdet.has_action]
    tie = vv.groupby(["attacker", "variant", "report_policy", "view"]).agg(n=("sid", "count"), ambiguous=("ambiguous", "mean"),
                                                          loc_top1=("loc_ok", "mean"), detected=("detected", "mean"),
                                                          loc_wrong=("loc_wrong", "mean"), set_size=("set_size", "mean"),
                                                          covered=("covered", "mean")).reset_index()
    return out, tie


# ---------------------------------------------------------------------------------------------
def _reusable(prev_dir, name, sids) -> pd.DataFrame:
    """Records of a previous analysis for scenario ids still present (ids are content keys, so the scenario and the
    generator source are identical); scenarios with an error record are recomputed."""
    if not prev_dir or not (Path(prev_dir) / name).exists():
        return pd.DataFrame()
    df = pd.read_pickle(Path(prev_dir) / name)
    bad = set(df.sid[df["error"].notna()]) if "error" in df else set()
    if name == "closed_loop.pkl":     # records of another version of sbrc_lib.closed_loop are recomputed
        ver = df["loop_version"] if "loop_version" in df else pd.Series(1, index=df.index)
        bad |= set(df.sid[ver != L.LOOP_VERSION])
    return df[df.sid.isin(sids - bad)].reset_index(drop=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--roots", nargs="+", required=True)
    ap.add_argument("--thresholds", required=True)
    ap.add_argument("--calib", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=7)
    ap.add_argument("--steps", default="index,loop,views,tables")
    ap.add_argument("--reuse", help="previous analysis dir: closed-loop/view records and route thresholds of "
                    "identical scenario ids (content keys) are reused instead of recomputed")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    steps = set(args.steps.split(","))
    thr = json.loads(Path(args.thresholds).read_text(encoding="utf-8"))
    if "index" in steps or not (out / "scenarios.pkl").exists():
        ix = L.index(*args.roots)
        ix["group"] = [group_of(r) for r in ix.itertuples()]
        ix.to_pickle(out / "scenarios.pkl")
        ix.drop(columns=["scenario"]).to_csv(out / "scenarios.csv", index=False)
    ix = pd.read_pickle(out / "scenarios.pkl")
    print(f"{len(ix)} scenarios", flush=True)
    if "loop" in steps:
        prev = _reusable(args.reuse, "closed_loop.pkl", set(ix.sid))
        todo = ix[~ix.sid.isin(set(prev.sid))] if len(prev) else ix
        recs = run_pool(_loop_one, todo.to_dict("records"), args.workers)
        loop = pd.concat([prev, pd.DataFrame(recs)], ignore_index=True) if len(prev) else pd.DataFrame(recs)
        print(f"closed-loop: {len(prev)} reused, {len(todo)} computed", flush=True)
        loop.to_pickle(out / "closed_loop.pkl")
        print("closed-loop records:", len(loop), "errors:", int(loop.get("error", pd.Series(dtype=object)).notna().sum()),
              flush=True)
    if "views" in steps:
        mon = ix[ix["mode"] == "monitor"]
        prev = _reusable(args.reuse, "views.pkl", set(mon.sid))
        mon = mon[~mon.sid.isin(set(prev.sid))] if len(prev) else mon
        items = [(r, {v: thr[f"{r['group']}|{v}"] for v in VIEWS}) for r in mon.to_dict("records")]
        res = run_pool(_views_one, items, args.workers)
        views = pd.DataFrame([x for lst in res for x in lst])
        views = pd.concat([prev, views], ignore_index=True) if len(prev) else views
        print(f"views: {prev.sid.nunique() if len(prev) else 0} scenarios reused, {len(mon)} computed", flush=True)
        views.to_pickle(out / "views.pkl")
        print("view replays:", len(views), "errors:", int((views.view == "error").sum()), flush=True)
    if "tables" in steps:
        loop = pd.read_pickle(out / "closed_loop.pkl")
        views = pd.read_pickle(out / "views.pkl")
        # route-parity baseline thresholds from the calibration roots (same rule: <= 1 rise per clean hour)
        reuse_thr = Path(args.reuse) / "route_thresholds.json" if args.reuse else None
        if reuse_thr is not None and reuse_thr.exists():
            route_thr = json.loads(reuse_thr.read_text(encoding="utf-8"))  # same calibration roots and thresholds
        else:
            route_thr = calibrate_route(args.calib, thr, args.workers) if args.calib else {}
        (out / "route_thresholds.json").write_text(json.dumps(route_thr, indent=1), encoding="utf-8")
        fa = fa_table(ix, views, route_thr)
        fa.to_csv(out / "fa.csv", index=False)
        det, vdet = detection_tables(ix, views, route_thr)
        det.to_csv(out / "detection.csv", index=False)
        vdet.drop(columns=["scenario", "rises"], errors="ignore").to_pickle(out / "view_episodes.pkl")
        mit, lat, curve, rr = mitigation_tables(ix, loop)
        mit.to_csv(out / "mitigation.csv", index=False)
        lat.to_csv(out / "latency.csv", index=False)
        curve.to_csv(out / "mitigation_curve.csv", index=False)
        rr.drop(columns=["scenario"], errors="ignore").to_pickle(out / "mitigation_episodes.pkl")
        srv, srv_sum = service_table(ix, loop)
        srv.to_csv(out / "service_pairs.csv", index=False)
        srv_sum.to_csv(out / "service.csv", index=False)
        # complementary: only episodes with an effectively protected request before t_off (audit 2026-11-20)
        if len(srv):
            service_summary(srv[srv.confirmed]).to_csv(out / "service_confirmed.csv", index=False)
        intervention_table(ix, loop).to_csv(out / "interventions.csv", index=False)
        attribution_table(vdet).to_csv(out / "attribution.csv", index=False)
        swap_coin(ix).to_csv(out / "swap_coin.csv", index=False)
        r1, tie = r1r2_table(ix, loop, vdet)
        r1.to_csv(out / "r1r2.csv", index=False)
        tie.to_csv(out / "r1r2_views.csv", index=False)
        print("tables written to", out)
    return 0


def _route_calib_one(row):
    row = SimpleNamespace(**row)
    import qra.control.campaign as cp
    from qra.control import detector
    d = Path(row.dir)
    graph = cp.build(row.scenario)["graph"]
    ep = pd.read_parquet(d / "epochs.parquet")
    store = detector.replay(graph, cp.load_received(d / "received.parquet"))
    return row.group, L.route_parity_series(store, ep.t_ps.to_numpy(np.int64), 60 * PS)


def calibrate_route(roots, thr, workers) -> dict:
    """Route-parity thresholds per calibration group with the protocol's rule for one stream (k = budget)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from calibrate import stream_threshold
    ix = L.index(*roots)
    ix = ix[(ix.condition == "none") & (ix["mode"] == "monitor")]
    ix["group"] = [group_of(r) for r in ix.itertuples()]
    res = run_pool(_route_calib_one, ix.to_dict("records"), workers)
    by: dict = {}
    for g, s in res:
        by.setdefault(g, []).append(np.asarray(s))
    out = {}
    for g, ser in by.items():
        hours = sum(len(s) for s in ser) / 3600
        out[g] = stream_threshold(ser, int(np.floor(hours)))
    return out


if __name__ == "__main__":
    sys.exit(main())
