"""Analysis library of the SBRC campaign (docs/sbrc/02_protocol.md §6-7). Analysis only: never imported by a run.

* :func:`index`            one row per scenario: factors, ground-truth episode, paths;
* :func:`closed_loop`      per-scenario closed-loop record: alarms, localization, rules, protected flow, service;
* :func:`replay_view`      detection and localization of any view on a monitor run, by replaying the controller's
                           policy offline on its received messages (the same code the online controller runs);
* :func:`route_parity_series` the per-route parity baseline (detects a local change, estimates no component);
* :func:`boot_ci`          seed-level percentile bootstrap.

Times are ps unless a column ends in ``_s``.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from qra.benchmark import inference as inf  # noqa: E402
from qra.control import campaign as cp, detector  # noqa: E402
from qra.control.policy import VIEWS, Policy, PolicyConfig  # noqa: E402

PS = 10**12
GRACE_PS = 60 * PS          # detection window extends to t_off + 60 s (benchmark rule)
# Version of the closed-loop record (``analyze.py --reuse`` recomputes records of another version).
#   1: fc84c99 (protected request = any rerouted request of F that avoided the attacker);
#   2: audit 2026-11-20: protected request as defined in docs/sbrc/02_protocol.md §6 ("usa rota instalada pela regra
#      contra o atacante"): diagnosis routes and detours caused by rules against other nodes no longer count. The
#      version-1 time is kept as ``t_protected_v1`` (with ``protected_v1_kind``) for the audit comparison.
LOOP_VERSION = 2
LABEL = {"abort": "abort", "operation_success": "op", "none": "clean", "benign_avail": "benign_avail",
         "benign_integ": "benign_integ"}


# ---------------------------------------------------------------------------------------------
# Index
# ---------------------------------------------------------------------------------------------
def exposure_label(sc: dict) -> str:
    if sc["topology"]["family"] == "r1r2":
        return "r1r2"
    tr = sc["traffic"]
    if tr.get("target_dest", "uniform") == "via_attacker":
        return "diag"
    return "low"


def target_label(sc: dict) -> str:
    att = sc["attack"]
    if att["condition"] not in cp.attacks.CONDITION_POLICY:
        return "-"
    if att.get("target_mode", "source") != "all":
        return "T"
    return "U=" if att.get("intensity", 1.0) == "matched" else "U"


def twin_key(sc: dict) -> str:
    """Scenario without the control mode, the diagnosis switch, the view and the channel: the monitor twin of a
    response arm (in monitor mode none of these changes the simulated network; the verification budget and the
    attacker's report policy are kept)."""
    s = json.loads(json.dumps(sc))
    for k in ("mode", "diagnose", "thresholds", "view", "channel"):
        s["control"].pop(k, None)
    for k in ("campaign", "description", "split"):
        s.pop(k, None)
    return cp.canonical(s)


def index(*roots) -> pd.DataFrame:
    rows = []
    for root in roots:
        for d in sorted(Path(root).glob("scenario=*")):
            m = d / "scenario.json"
            if not m.exists():
                continue
            meta = json.loads(m.read_text(encoding="utf-8"))
            sc = meta["scenario"]
            ep = json.loads((d / "episode.json").read_text(encoding="utf-8"))
            ch = sc["control"].get("channel") or {}
            rows.append(dict(
                sid=meta["scenario_id"], dir=str(d), campaign=sc.get("campaign"), family=sc["topology"]["family"],
                p_fail=float(sc["p_fail"]), exposure=exposure_label(sc), condition=sc["attack"]["condition"],
                variant=LABEL[sc["attack"]["condition"]], target=target_label(sc), mode=sc["control"]["mode"],
                view=sc["control"].get("view", "full"), diagnose=bool(sc["control"].get("diagnose", True)),
                report_policy=sc["attack"].get("report_policy", "honest"),
                channel="jitter" if ch.get("jitter_ms") or ch.get("loss") else "nominal",
                budget=float(sc["control"].get("budget", 0.2)), seed=int(sc["seed"]),
                attacker=ep["attacker"], target_node=ep["target"], targeted=ep["targeted"], kind=ep["kind"],
                intensity=ep["intensity"], t_on=ep["t_on_ps"], t_off=ep["t_off_ps"], horizon=ep["horizon_ps"],
                t_first_action=ep["t_first_action_ps"], n_actions=ep["n_actions"],
                n_opportunities=ep["n_opportunities"], exposed_planned=ep["n_requests_exposed_planned"],
                n_suppressed=ep.get("n_reports_suppressed", 0), controller_node=ep["controller_node"],
                twin=twin_key(sc), thresholds=json.dumps(sc["control"]["thresholds"], sort_keys=True),
                sim_wall_s=meta.get("sim_wall_s"), scenario=sc))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------------------------
# Closed-loop record
# ---------------------------------------------------------------------------------------------
def _crosses(path, node) -> bool:
    if not isinstance(path, str) or not path:
        return False
    return str(node) in path.split("-")[1:-1]


def _nodes(csv) -> set:
    """Nodes of a comma-separated list (the request's ``avoid`` field)."""
    if not isinstance(csv, str) or not csv:
        return set()
    return {int(v) for v in csv.split(",") if v.strip() not in ("", "nan", "None")}


def protected_mask(rq: pd.DataFrame, row) -> pd.Series:
    """Protected flow F: requests whose default route has the faulty/malicious node as interior node, from the target
    only for a targeted attack.

    The crossing is recomputed from ``default_route`` with ``row.attacker`` (audit 2026-11-20): the request table's own
    ``default_crosses_attacker`` refers to the attacker drawn for *that* run, which differs from the attack row's in the
    R1/R2 clean twin (placement drawn there, fixed at R1/R2/H in the attack runs). Identical for every other use."""
    m = pd.Series([_crosses(p, row.attacker) for p in rq.default_route], index=rq.index, dtype=bool)
    if row.kind == "attack" and row.targeted:
        m &= rq.src == row.target_node
    return m


def closed_loop(row) -> dict:
    d = Path(row.dir)
    acts = pd.read_parquet(d / "actions.parquet") if (d / "actions.parquet").stat().st_size else pd.DataFrame()
    rules = json.loads((d / "rules.json").read_text(encoding="utf-8"))
    rq = pd.read_parquet(d / "requests.parquet")
    a = row.attacker
    t_act = row.t_first_action
    out = dict(sid=row.sid)
    alarms = acts[acts.action == "alarm"].t_ps.to_numpy() if len(acts) else np.array([])
    out["n_alarms"] = len(alarms)
    out["t_alarm_first"] = float(alarms.min()) if len(alarms) else np.nan
    if pd.notna(t_act):
        ep = alarms[(alarms >= t_act) & (alarms < row.t_off + GRACE_PS)]
        out["t_alarm_ep"] = float(ep.min()) if len(ep) else np.nan
        out["n_alarms_pre_action"] = int((alarms < t_act).sum())
    else:
        out["t_alarm_ep"] = np.nan
        out["n_alarms_pre_action"] = len(alarms)
    locs = acts[acts.action.isin(["localized", "relocalized"])] if len(acts) else pd.DataFrame()
    if len(locs):
        first = locs.iloc[0]
        out.update(t_loc_first=float(first.t_ps), loc_first_node=int(first.node), loc_first_scope=str(first.scope),
                   loc_first_stream=str(first.stream), loc_first_selectivity=float(first.selectivity))
        good = locs[locs.node == a]
        out["t_loc_correct"] = float(good.t_ps.min()) if len(good) else np.nan
    else:
        out.update(t_loc_first=np.nan, loc_first_node=None, loc_first_scope=None, loc_first_stream=None,
                   loc_first_selectivity=np.nan, t_loc_correct=np.nan)
    first_dec = acts[acts.action.isin(["localized", "diagnose"])] if len(acts) else pd.DataFrame()
    if len(first_dec):
        sus = [int(v) for v in str(first_dec.iloc[0].suspects).split(",") if v not in ("", "nan", "None")]
        out.update(first_suspects=",".join(map(str, sus)), first_set_size=len(sus), first_covered=a in sus,
                   t_first_decision=float(first_dec.iloc[0].t_ps))
    else:
        out.update(first_suspects=None, first_set_size=np.nan, first_covered=False, t_first_decision=np.nan)
    diags = acts[acts.action == "diagnose"] if len(acts) else pd.DataFrame()
    out["n_diag"] = len(diags)
    out["t_diag_first"] = float(diags.t_ps.min()) if len(diags) else np.nan
    waits = acts[acts.action == "waiting"] if len(acts) else pd.DataFrame()
    out["last_wait_reason"] = str(waits.reason.iloc[-1]) if len(waits) else None
    # rules (respond: installed; monitor: would-be commands)
    rl = rules["rules"]
    good = [r for r in rl if r["node"] == a and not r.get("oracle")]
    bad = [r for r in rl if r["node"] != a]
    out["n_rules"] = len(rl)
    out["n_rules_innocent"] = len(bad) if row.kind != "none" else len(rl)
    out["rules_innocent_nodes"] = ",".join(str(r["node"]) for r in (rl if row.kind == "none" else bad))
    orc = [r for r in rl if r.get("oracle")]
    rule = (orc or good or [None])[0]
    F = protected_mask(rq, row)
    srcF = set(rq[F].src.astype(int))
    if rule is not None:
        inst = {int(k): v for k, v in rule["installed"].items()}
        ack = {int(k): v for k, v in rule.get("acks", {}).items()}
        rel = [inst[s] for s in srcF if s in inst]
        out.update(t_rule_cmd=float(rule["t_cmd"]), rule_scope=str(rule["scope"]),
                   t_rule_install=float(min(rel)) if rel else np.nan,
                   t_rule_ack=float(min(ack[s] for s in srcF if s in ack)) if any(s in ack for s in srcF) else np.nan,
                   t_rule_verified=float(rule["t_verified"]) if rule.get("t_verified") is not None else np.nan)
    else:
        out.update(t_rule_cmd=np.nan, rule_scope=None, t_rule_install=np.nan, t_rule_ack=np.nan,
                   t_rule_verified=np.nan)
    # protected flow
    rqF = rq[F].copy()
    rqF["crossed"] = [_crosses(p, a) for p in rqF.path]
    rqF["avoids_att"] = [a in _nodes(s) for s in rqF.avoid]
    ok = rqF.rerouted.astype(bool) & rqF.approved.fillna(False).astype(bool) & ~rqF.crossed
    diag_rq = rqF.diag.fillna(False).astype(bool)
    # protocol §6: the source had a rule against the attacker installed when it issued the request (``avoid``), the
    # request is not a diagnosis probe and its reserved path does not contain the attacker
    prot = rqF[ok & ~diag_rq & rqF.avoids_att]
    out["t_protected"] = float(prot.t_issue.min()) if len(prot) else np.nan
    out["protected_rid"] = int(prot.sort_values("t_issue").request_id.iloc[0]) if len(prot) else None
    v1 = rqF[ok].sort_values("t_issue")           # version-1 definition (kept for the audit)
    out["t_protected_v1"] = float(v1.t_issue.iloc[0]) if len(v1) else np.nan
    out["protected_v1_kind"] = (("diag" if bool(v1.diag.iloc[0]) else "rule_attacker" if bool(v1.avoids_att.iloc[0])
                                 else "rule_other") if len(v1) else None)
    out["loop_version"] = LOOP_VERSION
    t_inst = out["t_rule_install"]
    if pd.notna(t_inst):
        after = rqF[rqF.t_issue > t_inst]
        out["n_F_after_install"] = len(after)
        out["n_F_no_alternative"] = int(after.no_alternative.astype(bool).sum())
        out["n_F_in_transit"] = int(((rqF.t_issue <= t_inst) & (rqF.t_done.fillna(np.inf) > t_inst)).sum())
        out["actions_F_after_install"] = int(after.triggered.sum())
    else:
        out.update(n_F_after_install=0, n_F_no_alternative=0, n_F_in_transit=0, actions_F_after_install=0)
    tp = out["t_protected"]
    out["actions_F_after_protected"] = int(rqF[rqF.t_issue >= tp].triggered.sum()) if pd.notna(tp) else np.nan
    out["actions_F_total"] = int(rqF.triggered.sum())
    out["n_F"] = len(rqF)
    out["extra_hops_rerouted"] = float((rq[rq.rerouted.astype(bool)].hops -
                                        rq[rq.rerouted.astype(bool)].default_route.str.count("-")).mean()) \
        if rq.rerouted.astype(bool).any() else 0.0
    out["n_rerouted"] = int(rq.rerouted.astype(bool).sum())
    out["n_diag_requests"] = int(rq.diag.astype(bool).sum())
    return out


def service(rq: pd.DataFrame, row, lo: float, hi: float) -> dict:
    """Protected-flow service in [lo, hi): requests, deliveries reported, pairs consumed by the audit, pairs available
    to the application and good pairs (available and F(Phi+) > 0.5, audited from the delivered state, never seen by the
    controller)."""
    F = protected_mask(rq, row)
    w = rq[F & (rq.t_issue >= lo) & (rq.t_issue < hi)]
    succ = w.outcome == "SUCCESS"
    avail = succ & ~w.designated.astype(bool)
    good = avail & (w.above_threshold.fillna(0) == 1)
    return dict(n=len(w), delivered=int(succ.sum()), audit_consumed=int(w.verify_consumed.astype(bool).sum()),
                available=int(avail.sum()), good=int(good.sum()), fail=int(w.outcome.isin(["FAIL_SWAP", "TIMEOUT"]).sum()),
                rejected=int((w.outcome == "REJECTED").sum()), actions=int(w.triggered.sum()),
                F_mean=float(w[avail].del_F_phi_plus.mean()) if avail.any() else np.nan,
                hops_mean=float(w.hops.mean()) if len(w) else np.nan)


# ---------------------------------------------------------------------------------------------
# Offline replay of a view on a monitor run
# ---------------------------------------------------------------------------------------------
def replay_view(row, view: str, thresholds: dict, graph=None) -> dict:
    """Detection, localization and would-be rule of ``view`` on a monitor scenario (same policy code, offline)."""
    d = Path(row.dir)
    sc = row.scenario
    if graph is None:
        graph = cp.build(sc)["graph"]
    ep = pd.read_parquet(d / "epochs.parquet")
    store = detector.replay(graph, cp.load_received(d / "received.parquet"))
    c = sc["control"]
    cfg = PolicyConfig(mode="monitor", view=view, thresholds={k: float(v) for k, v in thresholds.items()},
                       window_ps=int(c.get("window_s", 60) * PS), step_ps=int(c.get("step_s", 1) * PS),
                       diagnose=bool(c.get("diagnose", True)))
    sent = []
    # statistics recomputed from the store: each view re-baselines after its own rules (never after another view's)
    pol = Policy(cfg, store, graph, lambda k, r, p: sent.append((k, r, p)))
    for t in ep.t_ps.to_numpy(np.int64):
        pol.step(int(t))
    acts = pd.DataFrame(pol.actions)
    alarms = acts[acts.action == "alarm"].t_ps.to_numpy() if len(acts) else np.array([])
    # union alarm series (rising edges over the whole run) for false-alarm accounting
    on = np.array([bool(r["alarm"]) for r in pol.epochs], bool)
    t = np.array([r["t_ps"] for r in pol.epochs], np.int64)
    rise = t[np.r_[on[:1], on[1:] & ~on[:-1]]]
    out = dict(sid=row.sid, view=view, rises=rise.tolist(), n_rises=len(rise), clean_s=len(ep))
    t_act = row.t_first_action
    if pd.notna(t_act):
        det = rise[(rise >= t_act) & (rise < row.t_off + GRACE_PS)]
        out["t_detect"] = float(det.min()) if len(det) else np.nan
        out["n_fa_pre_action"] = int((rise < t_act).sum())
    else:
        out["t_detect"] = np.nan
        out["n_fa_pre_action"] = len(rise)
    locs = acts[acts.action.isin(["localized", "relocalized"])] if len(acts) else pd.DataFrame()
    if pd.notna(out["t_detect"]) and len(locs):
        after = locs[locs.t_ps >= out["t_detect"]]
        first = after.iloc[0] if len(after) else None
    else:
        first = None
    dec = acts[acts.action.isin(["localized", "relocalized", "diagnose"])] if len(acts) else pd.DataFrame()
    if pd.notna(out["t_detect"]) and len(dec):
        d0 = dec[dec.t_ps >= out["t_detect"]]
        sus = [int(v) for v in str(d0.iloc[0].suspects).split(",") if v not in ("", "nan", "None")] if len(d0) else []
        out.update(set_size=len(sus) if len(d0) else np.nan, covered=row.attacker in sus,
                   first_decision=str(d0.iloc[0].action) if len(d0) else None)
    else:
        out.update(set_size=np.nan, covered=False, first_decision=None)
    if first is not None:
        out.update(t_loc=float(first.t_ps), loc_node=int(first.node), loc_correct=bool(first.node == row.attacker),
                   loc_scope=str(first.scope), loc_stream=str(first.stream), loc_suspects=str(first.suspects))
    else:
        out.update(t_loc=np.nan, loc_node=None, loc_correct=False, loc_scope=None, loc_stream=None, loc_suspects=None)
    reasons = acts["reason"].astype(str) if len(acts) and "reason" in acts else pd.Series(dtype=str)
    out["ambiguous"] = bool(len(acts) and ((acts.action == "diagnose").any() or reasons.str.startswith("ambiguous").any()))
    return out


# ---------------------------------------------------------------------------------------------
# Per-route parity baseline (detection only)
# ---------------------------------------------------------------------------------------------
def route_parity_series(store: detector.EvidenceStore, times: np.ndarray, window_ps: int) -> np.ndarray:
    """max over routes of the window z-score of parity disagreement, against the causal per-(hops, basis) reference of
    :func:`qra.benchmark.inference.parity_baseline` (items available before the window when >= 30, else all)."""
    st = store.streams["parity"]
    out = np.zeros(len(times))
    if not len(st):
        return out
    A = st.arrays()
    ta = A["t"]
    routes = np.array(["-".join(map(str, r)) for r in st.route], dtype=object)
    for k, t in enumerate(times):
        a = int(np.searchsorted(ta, t - window_ps, side="right"))
        b = int(np.searchsorted(ta, t, side="left"))
        if b <= a:
            continue
        ref = slice(0, a) if a >= detector.MIN_REFERENCE else slice(0, b)
        lam0 = inf.parity_baseline(A["hops"][ref], A["basis"][ref], A["y"][ref], A["hops"][a:b], A["basis"][a:b])
        q = (1 - lam0) / 2
        dis = 1 - A["y"][a:b]
        df = pd.DataFrame(dict(r=routes[a:b], d=dis, q=q))
        g = df.groupby("r").agg(d=("d", "sum"), e=("q", "sum"), v=("q", lambda x: float((x * (1 - x)).sum())))
        z = (g.d - g.e) / np.sqrt(np.maximum(g.v, 1e-9))
        out[k] = float(z.max())
    return out


# ---------------------------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------------------------
def boot_ci(values_by_seed: pd.Series, stat=np.mean, n: int = 1000, seed: int = 0, alpha: float = 0.05):
    """Percentile bootstrap over seeds (one value per seed, e.g. a 0/1 outcome or a paired difference)."""
    v = np.asarray(values_by_seed, float)
    v = v[~np.isnan(v)]
    if not len(v):
        return np.nan, np.nan, np.nan
    rng = np.random.default_rng(seed)
    bs = np.array([stat(v[rng.integers(0, len(v), len(v))]) for _ in range(n)])
    return float(stat(v)), float(np.quantile(bs, alpha / 2)), float(np.quantile(bs, 1 - alpha / 2))


def rising_count(series: np.ndarray, thr: float) -> int:
    a = np.asarray(series, float) >= thr
    return int(a[0]) + int((a[1:] & ~a[:-1]).sum()) if len(a) else 0
