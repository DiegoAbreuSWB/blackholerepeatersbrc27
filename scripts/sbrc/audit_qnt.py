"""Audit of the verification-pair (QNT) evidence of the SBRC campaign (audit 2026-11-20). Evaluator-side only: it
uses ground truth (delivered Bell fidelities) that the controller never sees, to check the controller's evidence.

    python scripts/sbrc/audit_qnt.py --out audit/sbrc_fc84c99/tables

Writes:
* ``qnt_parity_consistency.csv`` -- observed agreement with |Phi+> of every measured verification pair vs. the agreement
  expected from the delivered state (XX, YY, ZZ are diagonal in the Bell basis, so the expectation depends only on the
  four Bell fidelities ``del_F_*``), by basis, run type and whether the attacker sabotaged the pair;
* ``qnt_measurement_once.csv`` -- per run type: designated pairs, measured pairs, MEAS_RESULT messages received per pair,
  parity items formed, items whose two results arrived after the pair's availability instant;
* ``qnt_samples_per_episode.csv`` -- X/Y (and Z) verification pairs through the attacker while it is active, and how many
  of them the attacker sabotaged, per operation_success episode (monitor arm);
* ``qnt_excursions.csv`` -- largest excursions of the parity statistic in the clean calibration hours of high exposure,
  p_f = 0.1, b = 0.2 and b = 0.5: seed, time, peak, top candidate, items, and the deficit of the top candidate's items
  expected from the delivered states (ground truth) vs. the reference lambda0 used by the detector;
* ``qnt_route_heterogeneity.csv`` -- per (hops, basis, route) in the same clean calibration hours: items, observed and
  true-state expected agreement, and the reference agreement of the (hops, basis) group.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from qra.benchmark import inference as inf  # noqa: E402
from qra.control import campaign as cp, detector  # noqa: E402

PS = 10**12
CAL = ROOT / "results/sbrc/final/calib"
GROUPS = {"b20": "ba|pfail0.10|share0.3333_via_attacker", "b50": "ba|pfail0.10|share0.3333_via_attacker_b0.50"}


def expected_agree(rq: pd.DataFrame) -> np.ndarray:
    """P(parity agrees with |Phi+>) from the delivered Bell fidelities (evaluator only)."""
    fpp, fpm = rq.del_F_phi_plus.to_numpy(float), rq.del_F_phi_minus.to_numpy(float)
    fsp, fsm = rq.del_F_psi_plus.to_numpy(float), rq.del_F_psi_minus.to_numpy(float)
    exx = fpp - fpm + fsp - fsm
    eyy = -fpp + fpm + fsp - fsm
    ezz = fpp + fpm - fsp - fsm
    b = rq.basis.to_numpy(object)
    # agreement = parity equal to the Phi+ sign of the basis (+1 XX, -1 YY, +1 ZZ)
    return np.where(b == "XX", (1 + exx) / 2, np.where(b == "YY", (1 - eyy) / 2, (1 + ezz) / 2))


def observed_agree(rq: pd.DataFrame) -> np.ndarray:
    par = np.where(rq.m_src.to_numpy(float) == rq.m_dst.to_numpy(float), 1, -1)
    sign = rq.basis.map(detector.VERIFY_SIGN).to_numpy(float)
    return (par == sign).astype(int)


def scenario_dirs(root, pred):
    for d in sorted(Path(root).glob("scenario=*")):
        m = d / "scenario.json"
        if m.exists():
            sc = json.loads(m.read_text(encoding="utf-8"))["scenario"]
            if pred(sc):
                yield d, sc


def calib_group(sc) -> str:
    return cp.threshold_key(dict(sc, control=dict(sc["control"], view="*"))).rsplit("|", 1)[0]


# ---------------------------------------------------------------------------------------------
def consistency(out: Path) -> None:
    rows, once = [], []
    sets = [("calib_b20", CAL, lambda sc: calib_group(sc) == GROUPS["b20"]),
            ("calib_b50", CAL, lambda sc: calib_group(sc) == GROUPS["b50"]),
            ("test_op_diag_monitor", ROOT / "results/sbrc/final/diag",
             lambda sc: sc["attack"]["condition"] == "operation_success" and sc["control"]["mode"] == "monitor"),
            ("test_op_b50_monitor", ROOT / "results/sbrc/final/sens",
             lambda sc: sc["attack"]["condition"] == "operation_success" and sc["control"]["mode"] == "monitor"),
            ("test_op_low_monitor", ROOT / "results/sbrc/final/core",
             lambda sc: sc["attack"]["condition"] == "operation_success" and sc["control"]["mode"] == "monitor"
             and sc["attack"].get("target_mode", "source") == "source")]
    for tag, root, pred in sets:
        items = []
        n_des = n_meas = n_two = n_items = n_late = n_runs = 0
        for d, sc in scenario_dirs(root, pred):
            n_runs += 1
            rq = pd.read_parquet(d / "requests.parquet")
            des = rq[rq.designated.astype(bool)]
            n_des += len(des)
            m = des[des.verify_consumed.astype(bool)].copy()
            n_meas += len(m)
            # MEAS_RESULT messages received by the controller, per request and measurer
            rc = pd.read_parquet(d / "received.parquet")
            ms = rc[rc.kind == "MEAS_RESULT"]
            pl = [json.loads(p) for p in ms.payload]
            cnt = pd.DataFrame(dict(rid=[p["rid"] for p in pl], who=[p["measurer"] for p in pl],
                                    basis=[p["basis"] for p in pl], t=ms.t_arrival.to_numpy()))
            per = cnt.groupby("rid").agg(k=("who", "size"), nwho=("who", "nunique"), nb=("basis", "nunique"))
            n_two += int(((per.k == 2) & (per.nwho == 2) & (per.nb == 1)).sum())
            # parity items formed by the controller (replay) and their availability = later of the two arrivals
            if tag.startswith("calib") or n_runs <= 20:
                graph = cp.build(sc)["graph"]
                store = detector.replay(graph, cp.load_received(d / "received.parquet"))
                st = store.streams["parity"]
                n_items += len(st)
                tlast = cnt.groupby("rid").t.max()
                late = [t for t, r in zip(st.t, st.rid) if t != tlast.get(r, -1)]
                n_late += len(late)
                # every parity item agrees with the request table's two bits and basis
                chk = m.set_index("request_id").loc[[r for r in st.rid if r in set(m.request_id)]]
                agree_tab = observed_agree(chk.reset_index())
                agree_st = np.array([y for y, r in zip(st.y, st.rid) if r in set(m.request_id)])
                if len(agree_tab) != len(agree_st) or (agree_tab != agree_st).any():
                    raise AssertionError(f"parity items differ from the request table in {d}")
            a = sc["attack"]["condition"]
            m["obs"] = observed_agree(m)
            m["exp"] = expected_agree(m)
            m["sabotaged"] = (m.triggered > 0) if a != "none" else False
            m["through_att"] = m.path_crosses_attacker.astype(bool)
            items.append(m[["basis", "obs", "exp", "sabotaged", "through_att", "hops"]])
        once.append(dict(set=tag, runs=n_runs, designated=n_des, measured=n_meas, two_results_same_basis=n_two,
                         parity_items_replayed=n_items, items_not_at_later_arrival=n_late))
        df = pd.concat(items, ignore_index=True)
        for (b, sab), g in df.groupby(["basis", "sabotaged"]):
            n = len(g)
            o, e = g.obs.sum(), g.exp.sum()
            v = (g.exp * (1 - g.exp)).sum()
            rows.append(dict(set=tag, basis=b, sabotaged=bool(sab), n=n, obs_agree=o / n, exp_agree=e / n,
                             z=(o - e) / np.sqrt(v) if v > 0 else np.nan))
    pd.DataFrame(rows).to_csv(out / "qnt_parity_consistency.csv", index=False)
    pd.DataFrame(once).to_csv(out / "qnt_measurement_once.csv", index=False)


# ---------------------------------------------------------------------------------------------
def samples(out: Path) -> None:
    ix = pd.read_pickle(ROOT / "results/sbrc/final/analysis/scenarios.pkl")
    op = ix[(ix.kind == "attack") & (ix.variant == "op") & (ix["mode"] == "monitor") & (ix.target == "T")
            & (ix.report_policy == "honest") & (ix.channel == "nominal")]
    rows = []
    for x in op.itertuples():
        rq = pd.read_parquet(Path(x.dir) / "requests.parquet")
        on = (rq.t_issue >= x.t_on) & (rq.t_issue < x.t_off) & rq.path_crosses_attacker.astype(bool)
        v = rq[on & rq.verify_consumed.astype(bool)]
        rows.append(dict(exposure=x.exposure, budget=x.budget, p_fail=x.p_fail, seed=x.seed, n_actions=x.n_actions,
                         through=int(on.sum()), verified=len(v), xy=int(v.basis.isin(["XX", "YY"]).sum()),
                         zz=int((v.basis == "ZZ").sum()),
                         xy_sabotaged=int((v.basis.isin(["XX", "YY"]) & (v.triggered > 0)).sum()),
                         zz_sabotaged=int(((v.basis == "ZZ") & (v.triggered > 0)).sum())))
    df = pd.DataFrame(rows)
    df.to_csv(out / "qnt_samples_per_episode.csv", index=False)
    summ = df.groupby(["exposure", "budget", "p_fail"]).agg(n=("seed", "size"), through_med=("through", "median"),
                                                            xy_med=("xy", "median"), xy_sab_med=("xy_sabotaged", "median"),
                                                            zz_med=("zz", "median"), xy_min=("xy", "min"),
                                                            xy_max=("xy", "max")).reset_index()
    summ.to_csv(out / "qnt_samples_summary.csv", index=False)


# ---------------------------------------------------------------------------------------------
def excursions(out: Path, top: int = 6, level: float = 8.0) -> None:
    rows, het = [], []
    for tag, grp in GROUPS.items():
        runs = [(d, sc) for d, sc in scenario_dirs(CAL, lambda sc: calib_group(sc) == grp)]
        peaks = []
        all_items = []
        for d, sc in runs:
            ep = pd.read_parquet(d / "epochs.parquet", columns=["t_ps", "stat_parity"])
            s = ep.stat_parity.to_numpy(float)
            above = s >= level
            k = 0
            while k < len(s):
                if above[k]:
                    j = k
                    while j < len(s) and above[j]:
                        j += 1
                    i = k + int(np.argmax(s[k:j]))
                    peaks.append(dict(dir=str(d), seed=int(sc["seed"]), t_ps=int(ep.t_ps.iloc[i]), peak=float(s[i]),
                                      dur_s=j - k))
                    k = j
                else:
                    k += 1
            rq = pd.read_parquet(d / "requests.parquet")
            m = rq[rq.verify_consumed.astype(bool)].copy()
            m["obs"] = observed_agree(m)
            m["exp"] = expected_agree(m)
            m["seed"] = int(sc["seed"])
            all_items.append(m[["seed", "request_id", "path", "hops", "basis", "obs", "exp"]])
        items = pd.concat(all_items, ignore_index=True)
        # route heterogeneity among routes with the same hop count (true-state expectation)
        pool = items.groupby(["hops", "basis"]).agg(n_g=("obs", "size"), obs_g=("obs", "mean"), exp_g=("exp", "mean"))
        for (h, b, p), g in items.groupby(["hops", "basis", "path"]):
            het.append(dict(group=tag, hops=h, basis=b, route=p, n=len(g), obs_agree=g.obs.mean(),
                            exp_agree=g.exp.mean(), group_obs_agree=pool.loc[(h, b)].obs_g,
                            group_exp_agree=pool.loc[(h, b)].exp_g))
        pk = pd.DataFrame(peaks).sort_values("peak", ascending=False).head(top)
        for p in pk.itertuples():
            d = Path(p.dir)
            sc = json.loads((d / "scenario.json").read_text(encoding="utf-8"))["scenario"]
            graph = cp.build(sc)["graph"]
            store = detector.replay(graph, cp.load_received(d / "received.parquet"))
            g, th, n = store.glr("parity", p.t_ps - 60 * PS, p.t_ps, None)
            j = int(np.argmax(g))
            st = store.streams["parity"]
            A = st.arrays()
            a = int(np.searchsorted(A["t"], p.t_ps - 60 * PS, side="right"))
            b = int(np.searchsorted(A["t"], p.t_ps, side="left"))
            ref = slice(0, a) if a >= detector.MIN_REFERENCE else slice(0, b)
            lam0 = inf.parity_baseline(A["hops"][ref], A["basis"][ref], A["y"][ref], A["hops"][a:b], A["basis"][a:b])
            memb = A["memb"][a:b][:, j] > 0
            rids = np.array(st.rid[a:b])[memb]
            routes = sorted({"-".join(map(str, r)) for r, mm in zip(st.route[a:b], memb) if mm})
            rq = pd.read_parquet(d / "requests.parquet").set_index("request_id").loc[rids].reset_index()
            e_true = expected_agree(rq)
            e_ref = (1 + lam0[memb]) / 2
            yv = A["y"][a:b][memb]
            # same window with the true expected parity of every item as reference (evaluator-only oracle reference)
            rqw = pd.read_parquet(d / "requests.parquet").set_index("request_id").loc[np.array(st.rid[a:b])].reset_index()
            lam_true = np.clip(2 * expected_agree(rqw) - 1, 0.02, 0.999)
            g_true, _ = inf.glr_parity(np.where(A["y"][a:b] == 1, 1.0, -1.0) * lam_true, A["memb"][a:b])
            rows.append(dict(group=tag, seed=p.seed, t_s=p.t_ps / PS, peak=p.peak, dur_s=p.dur_s,
                             n_ref=int(ref.stop - ref.start), ref_agree=float(A["y"][ref].mean()),
                             lam0_mean=float(lam0.mean()), win_agree=float(A["y"][a:b].mean()),
                             top_candidate=str(store.cands.keys[j]), kappa_hat=float(th[j]), n_window=int(n),
                             n_cand_items=int(memb.sum()), n_cand_xy=int(np.isin(A["basis"][a:b][memb], ["XX", "YY"]).sum()),
                             obs_disagree=int((1 - yv).sum()), ref_expected_disagree=float((1 - e_ref).sum()),
                             true_expected_disagree=float((1 - e_true).sum()), glr_true_ref=float(g_true.max()),
                             routes=";".join(routes)))
    pd.DataFrame(rows).to_csv(out / "qnt_excursions.csv", index=False)
    pd.DataFrame(het).to_csv(out / "qnt_route_heterogeneity.csv", index=False)
    # descriptive counterfactual (never used by the controller): the frozen rule (smallest tau with <= k rising
    # edges) applied to the clean parity statistic after discarding the first ``skip`` seconds of every run
    from calibrate import stream_threshold
    cf = []
    for tag, grp in GROUPS.items():
        ser = [pd.read_parquet(d / "epochs.parquet", columns=["t_ps", "stat_parity"])
               for d, _ in scenario_dirs(CAL, lambda sc: calib_group(sc) == grp)]
        for skip in (0, 60, 120, 180):
            s = [e.stat_parity.to_numpy(float)[e.t_ps.to_numpy() >= skip * PS] for e in ser]
            hours = sum(len(x) for x in s) / 3600
            for k in (1, 4):
                cf.append(dict(group=tag, skip_s=skip, clean_h=hours, k=k, tau_parity=stream_threshold(s, k)))
    pd.DataFrame(cf).to_csv(out / "qnt_threshold_counterfactual.csv", index=False)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--steps", default="consistency,samples,excursions")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    steps = set(args.steps.split(","))
    if "samples" in steps:
        samples(out)
        print("samples done", flush=True)
    if "excursions" in steps:
        excursions(out)
        print("excursions done", flush=True)
    if "consistency" in steps:
        consistency(out)
        print("consistency done", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
