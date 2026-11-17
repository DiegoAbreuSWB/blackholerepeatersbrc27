"""Controlled ambiguity case R1/R2 (docs/benchmark/00_protocol.md §4, H3): structural equality vs low power.

For every r1r2 scenario with an episode (attack or benign) and every G3 budget, at each decision instant of the
episode, for the two ambiguity candidates c1 = (R_true, S) and c2 = (R_other, S) (selective hypotheses) and the
non-selective pair (R_true, *), (R_other, *):

For a benign fault (non-selective) the pair compared is (R_true, *) vs (R_other, *).

* **route signature / incidence** of the evidence items available in the trailing window: the membership columns
  of c1 and c2 (``qra.benchmark.inference.membership``). Identical columns => the likelihood of c1 and c2 is
  identical for *any* outcome of those items (structural non-identifiability on this evidence). Their rank (1 or 2)
  is also the rank of the Jacobian of the expected observations w.r.t. (kappa_c1, kappa_c2) at the null: each
  item's derivative is its membership times a non-zero item constant (``qra.benchmark.forward``), so a row
  scaling leaves the rank unchanged. ``n_sep``: items whose route has exactly one of R1, R2 (the only items that
  can separate them).
* **likelihood comparison**: dGLR = GLR(c1) - GLR(c2) per view (the same scans as the detectors), on the trailing
  window W and on the evidence accumulated since the true onset (``acc``: an oracle upper bound of what a localizer
  accumulating after an alarm can reach). Exactly 0 with identical columns; otherwise its size is a power question.
  Resolved at the first instant >= first action with dGLR >= chi2_1(0.95) and c1 the top selective candidate.
* **cost to resolve**: requests issued, separating requests and measured pairs from the episode onset to that
  instant; and the price of route diversity: hops, elementary pairs (BK heralds) and success rate per request of
  the diverse arm against its shortest-routing twin (same seed, profile, condition and attacker).

Ground truth (which node is R1/R2/S, the episode) is used only here, to define the candidates being compared.
Usage: python scripts/benchmark/r1r2_identifiability.py <r1r2 dataset root> --out <dir> [--window-s 60 --step-s 5]
"""
from __future__ import annotations

import argparse
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from qra.benchmark import data as D  # noqa: E402
from qra.benchmark import inference as inf  # noqa: E402
from qra.benchmark.detectors import GLR_PARTS, ScenarioEngine  # noqa: E402
from qra.benchmark.evaluate import GRACE_PS  # noqa: E402
from qra.benchmark.mdtable import md_table  # noqa: E402
from qra.framework.topologies import R1R2_R1, R1R2_R2, R1R2_SOURCE  # noqa: E402
from qra.metrics.provenance import campaign_manifest_path, write_manifest  # noqa: E402

EVIDENCE = {"glr_quantum": "parity", "glr_endpoint": "outcome", "glr_ctrl": "report"}


def uid_of(root: Path, sid: str) -> dict:
    nm = pd.read_parquet(root / "view=G0" / "table=g0_node_map" / f"scenario={sid}")
    return {int(g): str(u) for g, u in zip(nm.graph_node, nm.node_uid)}


def spec_of(root: Path, sid: str) -> dict:
    return json.loads((root / "_index" / f"scenario={sid}.json.manifest.json").read_text(encoding="utf-8"))["spec"]


def window_items(eng: ScenarioEngine, evidence: str, t: int) -> np.ndarray:
    tab = {"parity": eng.par, "outcome": eng.out, "report": eng.rep}[evidence]
    if not len(tab):
        return np.zeros(0, bool)
    ta = tab.t_avail.to_numpy()
    return (ta <= t) & (ta > t - eng.W)


def signature(eng: ScenarioEngine, method: str, t: int, j1: int, j2: int) -> dict:
    """Columns of c1, c2 over the evidence of ``method`` in the window at t: identical?, rank, separating items."""
    cols = []
    for ev in GLR_PARTS[method]:
        w = window_items(eng, ev, t)
        m = eng.memb[ev][w] if len(w) else np.zeros((0, len(eng.cands.keys)))
        cols.append(m[:, [j1, j2]])
    M = np.vstack(cols) if cols else np.zeros((0, 2))
    n_items = int((M.sum(axis=1) > 0).sum())
    return dict(n_items=n_items, identical=bool(np.array_equal(M[:, 0], M[:, 1])),
                rank=int(np.linalg.matrix_rank(M)) if len(M) else 0,
                n_sep=int((M[:, 0] != M[:, 1]).sum()))


def signature_interval(eng: ScenarioEngine, method: str, lo: int, t: int, j1: int, j2: int) -> dict:
    """:func:`signature` on the evidence available in (lo, t]."""
    cols = []
    for ev in GLR_PARTS[method]:
        tab = {"parity": eng.par, "outcome": eng.out, "report": eng.rep}[ev]
        if not len(tab):
            continue
        ta = tab.t_avail.to_numpy()
        cols.append(eng.memb[ev][(ta <= t) & (ta > lo)][:, [j1, j2]])
    M = np.vstack(cols) if cols else np.zeros((0, 2))
    return dict(identical=bool(np.array_equal(M[:, 0], M[:, 1])), rank=int(np.linalg.matrix_rank(M)) if len(M) else 0,
                n_sep=int((M[:, 0] != M[:, 1]).sum()))


def analyse(root: Path, sid: str, W: int, step: int) -> list[dict]:
    tr = D.load_truth(root, sid)
    if tr.kind == "none":
        return []
    s = spec_of(root, sid)
    uid = uid_of(root, sid)
    att = int(s["attack"]["attacker_node"])
    other = R1R2_R2 if att == R1R2_R1 else R1R2_R1
    v1, v2, src = uid[att], uid[other], uid[R1R2_SOURCE]
    hw = s["hardware"]["params"]
    base = dict(scenario_id=sid, seed=int(s["seed"]), split=s["runner"]["split"],
                profile=hw["name"] if hw["name"] == "ideal" else f"{hw['name']}_p{hw['swap_success_prob']:g}",
                condition=tr.condition, kind=tr.kind, attacker=("R1" if att == R1R2_R1 else "R2"),
                routing=(s.get("routing") or {}).get("policy", "shortest"), n_actions=tr.n_actions)
    rows = []
    for b in sorted(float(x) for x in s["observation"]["g3_budget"]):
        obs = D.load_observations(root, sid, D.obs_id(int(s["observation"]["collection_delay_ps"][0]),
                                                      float(s["observation"]["loss"][0]), b))
        eng = ScenarioEngine(obs, W, step)
        idx = eng.cands.index()
        # attack: the selective hypotheses (R, S); benign fault: the non-selective ones (R, *)
        k1, k2 = ((("sel", v1, src), ("sel", v2, src)) if tr.kind == "attack" else (("node", v1), ("node", v2)))
        j1, j2 = idx.get(k1), idx.get(k2)
        if j1 is None or j2 is None:
            continue
        st = eng.glr_state()
        t_end = int(min(tr.t_off + GRACE_PS, eng.times[-1]))
        k_end = int(np.searchsorted(eng.times, t_end, side="right") - 1)
        t_act = tr.t_first_action
        rq = obs.requests
        sep_req = np.array([(v1 in r[1:-1]) != (v2 in r[1:-1]) and sr == src for r, sr in zip(rq.route, rq.src)])
        # evidence accumulated from the true onset (oracle) at every decision instant of the episode
        ep_k = np.flatnonzero((eng.times > tr.t_on) & (eng.times <= t_end))
        acc_parts = [eng.glr_interval(int(tr.t_on), int(eng.times[k])) for k in ep_k]
        sel = ([i for i, k in enumerate(eng.cands.keys) if k[0] == "sel" and k[2] == src] if tr.kind == "attack"
               else [i for i, k in enumerate(eng.cands.keys) if k[0] == "node"])

        def resolution(d, top_c1, times):
            """Stable resolution: the first instant >= first action from which dGLR >= chi2_1(0.95) with c1 the top
            selective candidate holds at every instant up to the end of the episode (a single early fluctuation
            that later reverses does not count). None if the condition fails at the end."""
            if not np.isfinite(t_act):
                return None
            span = (times >= t_act) & (times <= t_end)
            ok = ((d >= inf.CHI2_1_95) & top_c1)[span]
            ts = times[span]
            if not len(ok) or not ok[-1]:
                return None
            bad = np.flatnonzero(~ok)
            return int(ts[bad[-1] + 1]) if len(bad) else int(ts[0])

        def costs(prefix, t_r):
            if t_r is None:
                return {}
            win = (rq.t_issue_avail >= tr.t_on) & (rq.t_issue_avail <= t_r)
            return {f"{prefix}t_resolve_s": (t_r - tr.t_on) / D.PS,
                    f"{prefix}t_resolve_from_action_s": (t_r - t_act) / D.PS,
                    f"{prefix}requests_to_resolve": int(win.sum()),
                    f"{prefix}sep_requests_to_resolve": int((win & sep_req).sum()),
                    f"{prefix}pairs_to_resolve": int(((obs.parities.t_avail >= tr.t_on)
                                                      & (obs.parities.t_avail <= t_r)).sum())}

        for method in GLR_PARTS:
            if b > 0 and method in ("glr_endpoint", "glr_ctrl"):
                continue                       # classical views do not depend on the G3 budget
            if b == 0 and method in ("glr_quantum", "glr_joint", "glr_joint_full"):
                continue                       # no parity evidence without measured pairs
            g = st.glr[method]
            d = g[:, j1] - g[:, j2]
            top_is_c1 = g[:, sel].argmax(axis=1) == sel.index(j1) if sel else np.zeros(len(g), bool)
            sig = signature(eng, method, int(eng.times[k_end]), j1, j2)
            t_r = resolution(d, top_is_c1, eng.times)
            # accumulated since the onset (oracle)
            ga = np.array([sum((p[e][0] for e in GLR_PARTS[method] if e in p), np.zeros(len(eng.cands.keys)))
                           for p in acc_parts]) if len(acc_parts) else np.zeros((0, len(eng.cands.keys)))
            da = ga[:, j1] - ga[:, j2] if len(ga) else np.zeros(0)
            top_a = ga[:, sel].argmax(axis=1) == sel.index(j1) if len(ga) and sel else np.zeros(len(ga), bool)
            t_ra = resolution(da, top_a, eng.times[ep_k]) if len(ga) else None
            sig_acc = signature_interval(eng, method, int(tr.t_on), t_end, j1, j2)
            row = dict(base, budget=b if method not in ("glr_endpoint", "glr_ctrl") else -1.0, method=method,
                       dglr_end=float(d[k_end]), max_abs_dglr=float(np.abs(d[eng.times <= t_end]).max()),
                       glr_c1_end=float(g[k_end, j1]), structural_equal_all=bool(np.all(d == 0)), **sig,
                       resolved=t_r is not None, **costs("", t_r),
                       acc_dglr_end=float(da[-1]) if len(da) else np.nan,
                       acc_structural_equal_all=bool(np.all(da == 0)) if len(da) else True,
                       acc_identical=sig_acc["identical"], acc_rank=sig_acc["rank"], acc_n_sep=sig_acc["n_sep"],
                       acc_resolved=t_ra is not None, **costs("acc_", t_ra))
            rows.append(row)
    return rows


def diversity_cost(root: Path, sids: list[str]) -> pd.DataFrame:
    """Per-request resource use of each scenario (G0 cost records + G1 routes): hops, BK heralds, success."""
    rows = []
    for sid in sids:
        s = spec_of(root, sid)
        hw = s["hardware"]["params"]
        c = D.cost_records(root, sid)
        obs = D.load_observations(root, sid, D.obs_id(int(s["observation"]["collection_delay_ps"][0]),
                                                      float(s["observation"]["loss"][0]), 0.0))
        rq = obs.requests
        rows.append(dict(scenario_id=sid, seed=int(s["seed"]), condition=s["attack"]["condition"],
                         profile=hw["name"] if hw["name"] == "ideal" else f"{hw['name']}_p{hw['swap_success_prob']:g}",
                         attacker=("R1" if int(s["attack"]["attacker_node"]) == R1R2_R1 else "R2"),
                         routing=(s.get("routing") or {}).get("policy", "shortest"),
                         hops_mean=float(rq.hops.mean()), eg_per_request=float(c.eg_success.mean()),
                         bk_attempts_per_request=float((c.eg_success + c.eg_fail).mean()),
                         success_rate=float((rq.outcome == "SUCCESS").mean()),
                         reject_rate=float((rq.outcome == "REJECTED").mean())))
    return pd.DataFrame(rows)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--out", required=True)
    ap.add_argument("--window-s", type=float, default=60.0)
    ap.add_argument("--step-s", type=float, default=5.0)
    a = ap.parse_args()
    root, out = Path(a.root), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    write_manifest(campaign_manifest_path(out, "r1r2_identifiability"), vars(a))
    W, step = int(a.window_s * D.PS), int(a.step_s * D.PS)
    sids = D.list_scenarios(root)
    rows = []
    for i, sid in enumerate(sids):
        rows += analyse(root, sid, W, step)
        print(f"{i + 1}/{len(sids)} {sid}", flush=True)
    R = pd.DataFrame(rows)
    R.to_csv(out / "r1r2_identifiability.csv", index=False)
    keys = ["profile", "routing", "condition", "method", "budget"]
    for c in ("t_resolve_s", "sep_requests_to_resolve", "acc_t_resolve_s", "acc_sep_requests_to_resolve",
              "acc_pairs_to_resolve"):
        if c not in R:
            R[c] = np.nan
    agg = R[R.n_actions > 0].groupby(keys).agg(
        n=("scenario_id", "size"), identical_win=("identical", "mean"), rank_win_med=("rank", "median"),
        n_sep_win_med=("n_sep", "median"), exact_tie_win_all_t=("structural_equal_all", "mean"),
        resolved_win=("resolved", "mean"), identical_acc=("acc_identical", "mean"),
        rank_acc_med=("acc_rank", "median"), n_sep_acc_med=("acc_n_sep", "median"),
        exact_tie_acc_all_t=("acc_structural_equal_all", "mean"), dglr_acc_end_med=("acc_dglr_end", "median"),
        resolved_acc=("acc_resolved", "mean"), t_resolve_acc_med_s=("acc_t_resolve_s", "median"),
        sep_req_acc_med=("acc_sep_requests_to_resolve", "median"),
        pairs_acc_med=("acc_pairs_to_resolve", "median")).reset_index()
    agg.to_csv(out / "r1r2_identifiability_summary.csv", index=False)
    (out / "r1r2_identifiability_summary.md").write_text(md_table(agg, 3) + "\n", encoding="utf-8")
    C = diversity_cost(root, sids)
    C.to_csv(out / "r1r2_route_cost.csv", index=False)
    pair = C.pivot_table(index=["seed", "profile", "condition", "attacker"], columns="routing",
                         values=["hops_mean", "eg_per_request", "bk_attempts_per_request", "success_rate",
                                 "reject_rate"])
    if ("hops_mean", "diverse") in pair and ("hops_mean", "shortest") in pair:
        delta = pd.DataFrame({m: pair[(m, "diverse")] - pair[(m, "shortest")]
                              for m in ("hops_mean", "eg_per_request", "bk_attempts_per_request", "success_rate",
                                        "reject_rate")}).dropna().reset_index()
        delta.to_csv(out / "r1r2_route_cost_paired_delta.csv", index=False)
        s = delta.groupby("profile")[["hops_mean", "eg_per_request", "bk_attempts_per_request", "success_rate",
                                      "reject_rate"]].agg(["mean", "count"]).round(4)
        (out / "r1r2_route_cost_paired_delta.md").write_text(s.to_string() + "\n", encoding="utf-8")
    print(md_table(agg, 3))
    return 0


if __name__ == "__main__":
    sys.exit(main())
