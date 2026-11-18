"""Benchmark pass 2: learned detectors, threshold calibration and test evaluation (docs/benchmark/00_protocol.md).

Inputs: one or more output directories of ``bench_series.py`` (series, features, meta) and their dataset roots.
Steps:
1. learned detectors (``--ml``): per (view, model, G3 budget, physics profile) fit on the ``--train-split`` windows,
   choose hyper-parameters by validation average precision, score every scenario; plus a metadata-only control;
2. thresholds: per (method, budget, calibration profile), the smallest tau with at most ``--fa-per-hour`` false alarms per clean
   hour on the ``--calib-split`` scenarios;
3. evaluation on the ``--test-split`` scenarios (and every scenario of ``--ood`` roots, with thresholds calibrated
   in distribution): false alarms, episode detection (pre-action rule, censoring), delays (s, requests, measured
   pairs), resources until the alarm, localization at the alarm and at the end of the episode, attribution;
4. per-scenario results (``scenario_results.parquet``) for the summaries and figures (``bench_report.py``).

Usage: python scripts/benchmark/bench_evaluate.py --series DIR[:ROOT] ... --out DIR [--ml] [--calib-split val]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from qra.benchmark import data as D  # noqa: E402
from qra.benchmark import evaluate as E  # noqa: E402
from qra.benchmark import inference as inf  # noqa: E402
from qra.benchmark import learn as L  # noqa: E402
from qra.benchmark.detectors import GLR_PARTS, METHOD_VIEW, ScenarioEngine  # noqa: E402
from qra.metrics.provenance import campaign_manifest_path, write_manifest  # noqa: E402

LOC_METHODS = {"glr_quantum": "glr_quantum", "glr_endpoint": "glr_endpoint", "glr_ctrl": "glr_ctrl",
               "glr_joint": "glr_joint", "glr_joint_full": "glr_joint_full", "route_anom": "route_anom",
               "cusum_node_src": "node_report_rate"}
ML_VIEWS = ("endpoint", "ctrl_full", "quantum", "joint", "joint_full")
# localization after an alarm at t_a: evidence accumulated over (t_a - W, t_a + h] for these horizons (s);
# "alarm" is h = 0 (the trailing window of the alarm itself). "oracle": accumulated over (t_on, t_off + grace]
# with the true onset, an upper bound reported apart (it uses the ground truth to choose the interval).
LOC_HORIZONS_S = (60, 120)


def load_series_dir(d: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    s = pd.read_parquet(d / "series")
    f = pd.read_parquet(d / "features")
    m = pd.read_parquet(d / "meta")
    m["budgets"] = m["budgets"].map(json.loads)
    return s, f, m


def add_meta_features(f: pd.DataFrame, m: pd.DataFrame) -> pd.DataFrame:
    mm = m.set_index("scenario_id")
    f = f.join(mm[["family", "profile", "cal_profile", "p_swap", "target_share"]], on="scenario_id")
    f["is_grid"] = (f.family == "grid").astype(float)
    f["is_ba"] = (f.family == "ba").astype(float)
    f["is_r1r2"] = (f.family == "r1r2").astype(float)
    f["is_ideal"] = (f.profile == "ideal").astype(float)
    f["pswap_lt1"] = (f.p_swap < 1).astype(float)
    f["target_share"] = f.target_share.astype(float).fillna(1 / 12)
    return f


def learned_series(f: pd.DataFrame, m: pd.DataFrame, train: str, val: str, log) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Score series of the learned detectors for every scenario; and their selection record."""
    split = m.set_index("scenario_id").split
    f = f.assign(split=f.scenario_id.map(split))
    out, rec = [], []
    budgets = sorted(f.budget.unique())
    for prof, fp in f.groupby("cal_profile"):
        for view in ML_VIEWS + ("meta",):
            quantum = view in ("quantum", "joint", "joint_full")
            for b in (budgets if quantum else [budgets[0]]):
                if quantum and b == 0:
                    continue
                fb = fp[fp.budget == b]
                tr, va = fb[fb.split == train], fb[fb.split == val]
                if tr.label_exec.sum() < 5 or va.label_exec.sum() < 1:
                    continue
                X = (lambda d: L.meta_features(d)) if view == "meta" else (lambda d, v=view: L.view_matrix(d, v))
                for name in (("lr",) if view == "meta" else tuple(L.MODELS)):
                    t0 = time.time()
                    model, params, ap = L.fit_select(name, X(tr), tr.label_exec.to_numpy(), X(va),
                                                     va.label_exec.to_numpy())
                    meth = f"ml_{name}_{view}"
                    score = model.predict_proba(X(fb))[:, 1]
                    out.append(pd.DataFrame({"scenario_id": fb.scenario_id.to_numpy(),
                                             "budget": b if quantum else -1.0, "method": meth,
                                             "t": fb.t.to_numpy(), "score": score}))
                    rec.append(dict(profile=prof, view=view, budget=b if quantum else -1.0, model=name,
                                    params=json.dumps(params), val_ap=ap, val_prevalence=float(va.label_exec.mean()),
                                    fit_s=time.time() - t0))
                    log(f"  ml {prof} {meth} b={b} val_ap={ap:.3f} {params}")
    s = pd.concat(out, ignore_index=True) if out else pd.DataFrame()
    if len(s):
        s["k"] = s.groupby(["scenario_id", "budget", "method"]).cumcount()
    return s, pd.DataFrame(rec)


def as_series(df: pd.DataFrame, meta_row) -> dict:
    return dict(times=df.t.to_numpy(np.int64), score=df.score.to_numpy(float), kind=meta_row.kind,
                t_on=int(meta_row.t_on), t_off=int(meta_row.t_off))


def calibrate_all(S: pd.DataFrame, m: pd.DataFrame, fixed_splits, ml_splits, fa: float) -> pd.DataFrame:
    """Thresholds for ``fa`` false alarms per clean hour. Fixed (non-learned) detectors have no fitted parameter, so
    they are calibrated on the clean time of every non-test split (``fixed_splits``); learned detectors only on the
    split that did not fit them (``ml_splits``)."""
    mm = m.set_index("scenario_id")
    sp = S.scenario_id.map(mm.split)
    is_ml = S.method.str.startswith("ml_")
    cal = S[(~is_ml & sp.isin(list(fixed_splits))) | (is_ml & sp.isin(list(ml_splits)))]
    rows = []
    for (meth, b, prof), g in cal.groupby(["method", "budget",
                                           cal.scenario_id.map(mm.cal_profile).rename("cal_profile")]):
        ser = [as_series(d.sort_values("t"), mm.loc[sid]) for sid, d in g.groupby("scenario_id")]
        c = E.calibrate(ser, fa)
        rows.append(dict(method=meth, budget=b, cal_profile=prof, **c, n_scen=len(ser)))
    return pd.DataFrame(rows)


def evaluate_test(S, m, thr, roots: dict, test_ids: set, log) -> pd.DataFrame:
    mm = m.set_index("scenario_id")
    th = thr.set_index(["method", "budget", "cal_profile"]).tau
    rows = []
    sub = S[S.scenario_id.isin(test_ids)]
    for sid, gs in sub.groupby("scenario_id"):
        mr = mm.loc[sid]
        root = Path(roots[mr.campaign])
        cost = D.cost_records(root, sid)
        engines = {}
        for b in mr.budgets:
            engines[b] = None
        for (meth, b), g in gs.groupby(["method", "budget"]):
            g = g.sort_values("t")
            tau = th.get((meth, b, mr.cal_profile), np.nan)
            if not np.isfinite(tau):
                continue
            times, score = g.t.to_numpy(np.int64), g.score.to_numpy(float)
            n_fa, hours = E.false_alarms(times, score, tau, mr.kind, int(mr.t_on), int(mr.t_off))
            base = dict(scenario_id=sid, method=meth, budget=b, tau=tau, n_fa=n_fa, clean_hours=hours)
            if mr.kind == "none":
                rows.append(base)
                continue
            ep = E.episode_outcome(times, score, tau, int(mr.t_on), int(mr.t_off), float(mr.t_first_action))
            row = {**base, **ep}
            budgets_q = [x for x in mr.budgets if x > 0]
            bq = b if b >= 0 else (max(mr.budgets))
            obs_b = b if b >= 0 else 0.0
            need_obs = ep["detected"] or meth in LOC_METHODS
            if need_obs:
                key = obs_b
                if engines.get(key) is None:
                    obs = D.load_observations(root, sid, D.obs_id(int(mr.delay_ps), float(mr.loss), key))
                    engines[key] = ScenarioEngine(obs, WINDOW_PS, STEP_PS)
                eng = engines[key]
                if ep["detected"]:
                    t_from = int(mr.t_on)
                    row.update({f"cost_{k}": v for k, v in E.counts_until(eng.obs, cost, t_from, ep["t_alarm"]).items()})
                    if np.isfinite(mr.t_first_action):
                        row.update({f"costact_{k}": v for k, v in
                                    E.counts_until(eng.obs, cost, int(mr.t_first_action), ep["t_alarm"]).items()})
                if meth in LOC_METHODS:
                    lm = LOC_METHODS[meth]
                    t_last = int(eng.times[-1])
                    points = []
                    if ep["detected"]:
                        ta = int(ep["t_alarm"])
                        points.append(("alarm", ta - WINDOW_PS, ta))
                        points += [(f"acc{h}", ta - WINDOW_PS, min(ta + h * D.PS, t_last)) for h in LOC_HORIZONS_S]
                    points.append(("oracle", int(mr.t_on), int(min(mr.t_off + E.GRACE_PS, t_last))))
                    for tag, lo, t_at in points:
                        loc = eng.localize_interval(lm, int(lo), int(t_at),
                                                    threshold=tau if lm != "node_report_rate" else 3.0)
                        row.update({f"loc_{tag}_top": loc.top_node, f"loc_{tag}_set": "|".join(loc.suspects),
                                    f"loc_{tag}_abstain": loc.abstain, f"loc_{tag}_reason": loc.reason,
                                    f"loc_{tag}_n": len(loc.suspects), f"loc_{tag}_t": int(t_at)})
                        if lm in GLR_PARTS and loc.top_node is not None:
                            sel, src = eng.selectivity(lm, int(t_at), loc.top_node, lo=int(lo))
                            row.update({f"att_{tag}_sel": sel, f"att_{tag}_src": src})
            rows.append(row)
        log(f"  eval {sid} {mr.condition} {mr.profile}")
    return pd.DataFrame(rows)


WINDOW_PS = 60 * D.PS
STEP_PS = 5 * D.PS


def main() -> int:
    global WINDOW_PS, STEP_PS
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", nargs="+", required=True, help="bench_series output dir:dataset root")
    ap.add_argument("--ood", nargs="*", default=[], help="out-of-distribution series dir:dataset root (test only)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--ml", action="store_true")
    ap.add_argument("--train-split", default="train")
    ap.add_argument("--calib-split", default="val", help="split of the learned detectors' thresholds")
    ap.add_argument("--fixed-calib-splits", default="train,val",
                    help="splits whose clean time calibrates the non-learned detectors (comma separated)")
    ap.add_argument("--test-split", default="test")
    ap.add_argument("--fa-per-hour", type=float, default=1.0)
    ap.add_argument("--window-s", type=float, default=60.0)
    ap.add_argument("--step-s", type=float, default=5.0)
    a = ap.parse_args()
    WINDOW_PS, STEP_PS = int(a.window_s * D.PS), int(a.step_s * D.PS)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    logf = open(out / "evaluate.log", "w", encoding="utf-8")

    def log(msg):
        print(msg, flush=True)
        logf.write(msg + "\n")

    write_manifest(campaign_manifest_path(out, "bench_evaluate"), vars(a))
    roots, Ss, Fs, Ms, ood_ids = {}, [], [], [], set()
    for spec_ in a.series + a.ood:
        d, root = spec_.split("::") if "::" in spec_ else (spec_, None)
        s, f, m = load_series_dir(Path(d))
        if root:
            for c in m.campaign.unique():
                roots[c] = root
        if spec_ in a.ood:
            ood_ids |= set(m.scenario_id)
        Ss.append(s)
        Fs.append(f)
        Ms.append(m)
    S, F, M = pd.concat(Ss, ignore_index=True), pd.concat(Fs, ignore_index=True), pd.concat(Ms, ignore_index=True)
    # calibration groups: the R1/R2 identifiability case (own topology and demand) is calibrated on its own clean
    # time; every other family (and the OOD topology, which only borrows thresholds) on the main families
    M["cal_profile"] = np.where(M.family.eq("r1r2"), "r1r2", "main") + ":" + M.profile.astype(str)
    log(f"{M.scenario_id.nunique()} scenarios; splits {M.split.value_counts().to_dict()}; ood {len(ood_ids)}")
    if a.ml:
        F = add_meta_features(F, M)
        ind = F[~F.scenario_id.isin(ood_ids)]
        mls, rec = learned_series(ind, M[~M.scenario_id.isin(ood_ids)], a.train_split, a.calib_split, log)
        rec.to_csv(out / "ml_selection.csv", index=False)
        if len(ood_ids) and len(mls):
            # OOD scenarios are scored by the in-distribution models: refit is not allowed, so re-score them
            mls_ood, _ = learned_series_ood(F, M, ind, ood_ids, a.train_split, a.calib_split, log)
            mls = pd.concat([mls, mls_ood], ignore_index=True)
        if len(mls):
            mls.to_parquet(out / "ml_series.parquet", index=False)   # learned score series (all splits)
        S = pd.concat([S, mls], ignore_index=True)
    ind_M = M[~M.scenario_id.isin(ood_ids)]
    fixed = sorted(set(a.fixed_calib_splits.split(",")) | {a.calib_split})
    if a.test_split in fixed:
        raise SystemExit("the test split cannot be used for calibration")
    log(f"calibration: fixed detectors on splits {fixed}; learned detectors on [{a.calib_split}]")
    thr = calibrate_all(S[S.scenario_id.isin(set(ind_M.scenario_id))], ind_M, fixed, [a.calib_split], a.fa_per_hour)
    thr.to_csv(out / "thresholds.csv", index=False)
    log(f"thresholds: {len(thr)}")
    test_ids = set(ind_M[ind_M.split == a.test_split].scenario_id) | ood_ids
    res = evaluate_test(S, M, thr, roots, test_ids, log)
    res = res.merge(M.drop(columns=["budgets"]), on="scenario_id", how="left")
    res["ood"] = res.scenario_id.isin(ood_ids)
    res.to_parquet(out / "scenario_results.parquet", index=False)
    M.drop(columns=["budgets"]).to_csv(out / "meta.csv", index=False)
    log(f"rows {len(res)}")
    return 0


def learned_series_ood(F, M, ind, ood_ids, train, val, log):
    """Score OOD scenarios with models trained on in-distribution windows only (same selection procedure)."""
    split = M.set_index("scenario_id").split
    ind = ind.assign(split=ind.scenario_id.map(split))
    ood = F[F.scenario_id.isin(ood_ids)]
    out = []
    for prof, fp in ood.groupby("cal_profile"):
        ip = ind[ind.cal_profile == prof]
        for view in ML_VIEWS:
            quantum = view in ("quantum", "joint", "joint_full")
            for b in (sorted(fp.budget.unique()) if quantum else [sorted(fp.budget.unique())[0]]):
                if quantum and b == 0:
                    continue
                ib = ip[ip.budget == b]
                tr, va = ib[ib.split == train], ib[ib.split == val]
                if tr.label_exec.sum() < 5 or va.label_exec.sum() < 1:
                    continue
                fb = fp[fp.budget == b]
                for name in L.MODELS:
                    model, _, _ = L.fit_select(name, L.view_matrix(tr, view), tr.label_exec.to_numpy(),
                                               L.view_matrix(va, view), va.label_exec.to_numpy())
                    out.append(pd.DataFrame({"scenario_id": fb.scenario_id.to_numpy(), "budget": b if quantum else -1.0,
                                             "method": f"ml_{name}_{view}", "t": fb.t.to_numpy(),
                                             "score": model.predict_proba(L.view_matrix(fb, view))[:, 1]}))
    s = pd.concat(out, ignore_index=True) if out else pd.DataFrame()
    if len(s):
        s["k"] = s.groupby(["scenario_id", "budget", "method"]).cumcount()
    return s, None


if __name__ == "__main__":
    sys.exit(main())
