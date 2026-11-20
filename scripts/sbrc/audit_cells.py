"""Audit of the SBRC final campaign (audit 2026-11-20): population, per-cell denominators, detection vs. mitigation,
paired-arm equivalence, service window, reach of the mitigation, false alarms, localization and R1/R2.

    python scripts/sbrc/audit_cells.py --analysis audit/sbrc_fc84c99/analysis_v2 --out audit/sbrc_fc84c99/tables

Reads the analysis records (``scenarios.pkl``, ``closed_loop.pkl`` of version >= 2, ``view_episodes.pkl``) and, per
episode, the raw files of each scenario directory (requests, rules, actions, received messages). Evaluator-side: ground
truth (attacker, first action, delivered states) is used only to score the controller.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbrc_lib as L  # noqa: E402

PS = L.PS
ARM = ["exposure", "variant", "target", "p_fail", "budget", "report_policy", "channel", "view", "diagnose", "mode"]
BLOCK = {"sbrc_final_core": "teste", "sbrc_final_diag": "teste", "sbrc_final_sens": "teste",
         "sbrc_final_r1r2": "teste", "sbrc_final_r1r2_tie": "exploratório (D-final-1)"}


def frac(k, n) -> str:
    return f"{int(k)}/{int(n)}" if n else "0/0"


def garwood(k: int, h: float, alpha: float = 0.05) -> tuple[float, float]:
    """Exact Poisson interval of a rate (k events in h hours)."""
    lo = stats.chi2.ppf(alpha / 2, 2 * k) / 2 / h if k > 0 else 0.0
    hi = stats.chi2.ppf(1 - alpha / 2, 2 * k + 2) / 2 / h
    return float(lo), float(hi)


# ---------------------------------------------------------------------------------------------
# 1. population
# ---------------------------------------------------------------------------------------------
def population(ix: pd.DataFrame, out: Path) -> None:
    calib = L.index(ROOT / "results/sbrc/final/calib")
    calib["split"] = "calibração"
    ix = ix.assign(split=ix.campaign.map(BLOCK))
    allx = pd.concat([calib, ix], ignore_index=True)
    allx["intensity_kind"] = np.where(allx.kind != "attack", "-", np.where(allx.target == "U=", "equiparada",
                                                                            "1 (toda oportunidade)"))
    cols = ["split", "campaign", "family", "exposure", "kind", "variant", "target", "intensity_kind", "mode", "view",
            "diagnose", "report_policy", "channel", "budget"]
    g = allx.groupby(cols, dropna=False).agg(n=("sid", "size"),
                                             p_f=("p_fail", lambda s: ",".join(f"{v:g}" for v in sorted(set(s)))),
                                             seeds=("seed", lambda s: f"{s.min()}-{s.max()} ({s.nunique()})"))
    g.reset_index().to_csv(out / "pop_inventory.csv", index=False)
    tot = allx.groupby(["split", "campaign"]).size().rename("n").reset_index()
    tot.to_csv(out / "pop_totals.csv", index=False)
    print(tot.to_string(index=False))
    print("calibração", len(calib), "teste", int((ix.split == "teste").sum()), "exploratório",
          int((ix.split != "teste").sum()))


# ---------------------------------------------------------------------------------------------
# 2. per-episode audit record (attack scenarios, every arm)
# ---------------------------------------------------------------------------------------------
def _nodes(s) -> set:
    return L._nodes(s)


def episode_audit(x: dict) -> dict:
    """Everything the per-cell tables need about one attack scenario, from its raw files."""
    d = Path(x["dir"])
    a, t_off, t1 = x["attacker"], x["t_off"], x["t_first_action"]
    rq = pd.read_parquet(d / "requests.parquet")
    rules = json.loads((d / "rules.json").read_text(encoding="utf-8"))
    acts = pd.read_parquet(d / "actions.parquet") if (d / "actions.parquet").stat().st_size else pd.DataFrame()
    row = SimpleRow(x)
    F = L.protected_mask(rq, row)
    srcF = sorted(set(rq[F].src.astype(int)))
    out = dict(sid=x["sid"], n_srcF=len(srcF))
    rl = rules["rules"]
    good = [r for r in rl if r["node"] == a]
    inst_any = [v for r in good for v in r["installed"].values()]
    inst_F = [v for r in good for s, v in r["installed"].items() if int(s) in srcF]
    out["t_good_install_any"] = float(min(inst_any)) if inst_any else np.nan
    out["t_good_install_F"] = float(min(inst_F)) if inst_F else np.nan
    out["t_good_cmd_first"] = float(min(r["t_cmd"] for r in good)) if good else np.nan
    out["n_good_rules"] = len(good)
    out["n_rules_total"] = len(rl)
    # sources of F covered by a rule against the attacker installed before t_off
    cov = {int(s) for r in good for s, v in r["installed"].items() if v < t_off}
    out["n_srcF_covered"] = len(cov & set(srcF))
    # online localization after the online alarm of the episode
    if len(acts) and pd.notna(x.get("t_alarm_ep", np.nan)):
        loc = acts[acts.action.isin(["localized", "relocalized"]) & (acts.t_ps >= x["t_alarm_ep"])]
        out["online_loc_node"] = int(loc.node.iloc[0]) if len(loc) else None
    else:
        out["online_loc_node"] = None
    # requests of F after the first installation (at an F source) of a rule against the attacker, before t_off
    rqF = rq[F].copy()
    rqF["crossed"] = [L._crosses(p, a) for p in rqF.path]
    rqF["avoids_att"] = [a in _nodes(s) for s in rqF.avoid]
    ti = out["t_good_install_F"]
    if pd.notna(ti):
        w = rqF[(rqF.t_issue > ti) & (rqF.t_issue < t_off)]
        out["F_win_n"] = len(w)
        out["F_win_under_rule"] = int(w.avoids_att.sum())
        out["F_win_no_alt"] = int(w.no_alternative.astype(bool).sum())
        out["F_win_rejected"] = int((~w.approved.fillna(False).astype(bool)).sum())
        out["F_win_protected"] = int((w.avoids_att & w.rerouted.astype(bool) & ~w.diag.astype(bool)
                                      & w.approved.fillna(False).astype(bool) & ~w.crossed).sum())
        out["F_in_transit"] = int(((rqF.t_issue <= ti) & (rqF.t_done.fillna(np.inf) > ti)).sum())
    else:
        out.update(F_win_n=0, F_win_under_rule=0, F_win_no_alt=0, F_win_rejected=0, F_win_protected=0, F_in_transit=0)
    # reach after the first effectively protected request (version 2)
    tp = x.get("t_protected", np.nan)
    if pd.notna(tp) and tp < t_off:
        w = rqF[(rqF.t_issue >= tp) & (rqF.t_issue < t_off)]
        ap = w.approved.fillna(False).astype(bool)
        out["post_n"] = len(w)
        out["post_avoid"] = int((ap & ~w.crossed).sum())
        out["post_cross"] = int((ap & w.crossed).sum())
        out["post_actions"] = int(w.triggered.sum())
        out["post_srcs"] = len(set(w.src))
        out["post_srcs_cross"] = len(set(w[ap & w.crossed].src))
    else:
        out.update(post_n=0, post_avoid=0, post_cross=0, post_actions=0, post_srcs=0, post_srcs_cross=0)
    # malicious actions: on F (default route through the attacker) and on all traffic, during the attack
    on = (rq.t_issue >= x["t_on"]) & (rq.t_issue < t_off)
    out["act_F"] = int(rq[F].triggered.sum())
    out["act_all"] = int(rq.triggered.sum())
    out["exposed_all_on"] = int((rq.default_crosses_attacker.astype(bool) & on).sum())
    out["exposed_all_on_avoid"] = int((rq.default_crosses_attacker.astype(bool) & on
                                       & ~rq.path_crosses_attacker.astype(bool)
                                       & rq.approved.fillna(False).astype(bool)).sum())
    # suppressed reports: what the attacker still reported for the target while active (evaluator view)
    if x["report_policy"] == "suppress" or x["exposure"] in ("diag", "r1r2"):
        rc = pd.read_parquet(d / "received.parquet")
        sw = rc[rc.kind == "SWAP_REPORT"]
        pl = [json.loads(p) for p in sw.payload]
        src_of = dict(zip(rq.request_id, rq.src))
        rows = [(p["node"], src_of.get(p["rid"]), p["success"], t) for p, t in zip(pl, sw.t_arrival)]
        r = [z for z in rows if z[0] == a and z[1] == x["target_node"] and x["t_on"] <= z[3] < t_off + 60 * PS]
        out["att_rep_tgt_ok"] = sum(1 for z in r if z[2])
        out["att_rep_tgt_fail"] = sum(1 for z in r if not z[2])
    return out


class SimpleRow:
    def __init__(self, d):
        self.__dict__.update(d)


def _ep_one(x):
    try:
        return episode_audit(x)
    except Exception as e:  # noqa: BLE001
        return dict(sid=x["sid"], error=repr(e))


# ---------------------------------------------------------------------------------------------
# 4. paired-arm equivalence up to the first intervention
# ---------------------------------------------------------------------------------------------
KEYS = ["request_id", "src", "dst", "route", "path", "outcome", "t_issue", "t_done", "triggered", "n_fail_natural",
        "swaps", "designated", "basis", "m_src", "m_dst", "del_F_phi_plus"]


def _digest(df: pd.DataFrame) -> list:
    z = df[KEYS].copy()
    z["del_F_phi_plus"] = z.del_F_phi_plus.round(12)
    z = z.astype(object).where(z.notna(), "NA")
    return ["|".join(map(str, r)) for r in z.itertuples(index=False)]


def twin_check(pair) -> dict:
    x, m = pair
    dr, dm = Path(x["dir"]), Path(m["dir"])
    rules = json.loads((dr / "rules.json").read_text(encoding="utf-8"))
    cmds = [r["t_cmd"] for r in rules["rules"]] + [g["t_cmd"] for g in rules["diags"]]
    t_int = float(min(cmds)) if cmds else np.inf
    rr, rm = pd.read_parquet(dr / "requests.parquet"), pd.read_parquet(dm / "requests.parquet")
    out = dict(sid=x["sid"], twin_sid=m["sid"], t_int=t_int, n_cmds=len(cmds))
    for tag, sel in (("done", lambda q: q.t_done.fillna(np.inf) < t_int), ("issued", lambda q: q.t_issue < t_int)):
        a, b = rr[sel(rr)].sort_values("request_id"), rm[sel(rm)].sort_values("request_id")
        same_ids = list(a.request_id) == list(b.request_id)
        diff = (len(a) != len(b)) or not same_ids or (_digest(a) != _digest(b))
        out[f"n_{tag}_before"] = len(a)
        out[f"{tag}_differ"] = bool(diff)
        if diff and same_ids:
            da, db = _digest(a), _digest(b)
            out[f"{tag}_first_diff_rid"] = int(a.request_id.iloc[[i for i, (p, q) in enumerate(zip(da, db)) if p != q][0]])
    # controller-side: received messages and decisions before the first command
    ca, cb = pd.read_parquet(dr / "received.parquet"), pd.read_parquet(dm / "received.parquet")
    ca, cb = ca[ca.t_arrival < t_int], cb[cb.t_arrival < t_int]
    out["received_differ"] = bool(len(ca) != len(cb) or list(ca.payload) != list(cb.payload)
                                  or list(ca.t_arrival) != list(cb.t_arrival))
    ea, eb = pd.read_parquet(dr / "epochs.parquet"), pd.read_parquet(dm / "epochs.parquet")
    ea, eb = ea[ea.t_ps <= t_int], eb[eb.t_ps <= t_int]
    cols = ["t_ps", "alarm", "stat_outcome", "stat_report", "stat_parity"]
    out["epochs_differ"] = bool(len(ea) != len(eb) or not np.allclose(ea[cols[2:]].fillna(-1).to_numpy(float),
                                                                      eb[cols[2:]].fillna(-1).to_numpy(float))
                                or list(ea.alarm) != list(eb.alarm)) if x["mode"] != "oracle" else None
    ta, tb = x["t_first_action"], m["t_first_action"]
    out["first_action_resp"] = ta
    out["first_action_mon"] = tb
    first = np.nanmin([ta if pd.notna(ta) else np.inf, tb if pd.notna(tb) else np.inf])
    out["first_action_before_int"] = bool(first < t_int)
    out["first_action_equal"] = bool((pd.isna(ta) and pd.isna(tb)) or ta == tb)
    return out


def _twin_one(pair):
    try:
        return twin_check(pair)
    except Exception as e:  # noqa: BLE001
        return dict(sid=pair[0]["sid"], error=repr(e))


def run_pool(fn, items, workers):
    if workers <= 1:
        return [fn(x) for x in items]
    with mp.get_context("spawn").Pool(workers) as pool:
        return pool.map(fn, items, chunksize=4)


# ---------------------------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", required=True)
    ap.add_argument("--views", default=str(ROOT / "results/sbrc/final/analysis/view_episodes.pkl"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--steps", default="population,episodes,twins")
    args = ap.parse_args()
    an, out = Path(args.analysis), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    steps = set(args.steps.split(","))
    ix = pd.read_pickle(an / "scenarios.pkl")
    loop = pd.read_pickle(an / "closed_loop.pkl")
    assert (loop.loop_version == L.LOOP_VERSION).all(), "closed-loop records of an older version"
    if "population" in steps:
        population(ix, out)
    if "episodes" in steps:
        att = ix[ix.kind == "attack"].merge(loop, on="sid")
        recs = run_pool(_ep_one, att.drop(columns=["scenario"]).to_dict("records"), args.workers)
        ep = pd.DataFrame(recs)
        print("episode audit records:", len(ep), "errors:", int(ep.get("error", pd.Series(dtype=object)).notna().sum()))
        ep.to_pickle(out / "_episode_audit.pkl")
    if "twins" in steps:
        mon = ix[ix["mode"] == "monitor"].set_index("twin")
        pairs = []
        for x in ix[ix["mode"].isin(["respond", "oracle"])].merge(loop[["sid", "t_alarm_ep"]], on="sid").itertuples():
            if x.twin in mon.index:
                m = mon.loc[x.twin]
                m = m.iloc[0] if isinstance(m, pd.DataFrame) else m
                pairs.append((dict(sid=x.sid, dir=x.dir, mode=x.mode, t_first_action=x.t_first_action),
                              dict(sid=m.sid, dir=m.dir, t_first_action=m.t_first_action)))
        recs = run_pool(_twin_one, pairs, args.workers)
        tw = pd.DataFrame(recs)
        print("twin checks:", len(tw), "errors:", int(tw.get("error", pd.Series(dtype=object)).notna().sum()))
        tw.to_pickle(out / "_twins.pkl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
