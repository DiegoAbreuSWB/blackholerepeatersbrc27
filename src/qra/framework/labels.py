"""Ground-truth labels for IDS tasks (``docs/ids/03_labels_observability.md``).

Labels are derived **only** from the G0 event log (``ctrl.event_log`` as a DataFrame, contract in
``docs/ids/07_implementation_contracts.md``) and the attack truth table; they never look at an exported
view or a feature. They live in their own tables and are joined to features only at training time, by
(scenario, unit, ``t_decision_ps``).

Conventions:

* Windows are half-open intervals ``[t_start_ps, t_end_ps)`` for labels; the decision instant is
  ``t_decision_ps = t_end_ps``. With ``stride_ps == width_ps`` every event falls in exactly one window.
* Node identities are normalised to graph indices: ``"n12"``, ``"12"`` and ``12`` are the same node
  (events use ``"n<v>"``, routes ``"0-1-2"``, the truth table may use either).
* Truth table (one row per node or per attacker). Columns used, all optional except a node column:
  ``node`` (or ``node_index`` / ``graph_node`` / ``node_name``; else ``node_uid``), ``is_attacker``
  (absent => every row is an attacker), ``node_uid`` (exported uid, reported in ``*_uids`` columns;
  absent => the graph index), ``targets`` (iterable, scalar or ``"a,b"`` string), ``target_role`` or
  ``target_mode`` (initiator/src, responder/dst, either, none), ``targeted`` (bool),
  ``t_on_ps`` / ``t_off_ps`` (attack epoch; ``None`` => unbounded on that side).
* Target condition mirrors ``QBHAPolicy.eligible``: an interior attacker exposes a request when it is
  untargeted, or when the request's initiator (``src``), responder (``dst``) or either, per its role,
  is one of its targets.
"""
from __future__ import annotations

from collections.abc import Iterable, Sequence

import numpy as np
import pandas as pd

NODE_COLUMNS = ("node", "node_index", "graph_node", "node_name")
FAILURE_OUTCOMES_EXCLUDED = ("SUCCESS",)
_ROLE_ALIASES = {
    "initiator": "src", "src": "src", "source": "src", "origin": "src", "group": "src",
    "responder": "dst", "dst": "dst", "destination": "dst",
    "either": "either", "any": "either", "both": "either", "src_or_dst": "either",
    "none": "all", "untargeted": "all", "all": "all",
}
_INF = np.iinfo(np.int64).max
# Ground-truth columns of the label tables below (only those that cannot be an observable G1 column);
# ``qra.framework.features`` refuses a G1 table or a feature request that carries one.
LABEL_COLUMNS = frozenset({
    "exposure", "exposure_in_epoch", "exposed_attacker_uids", "action_decided", "action_executed",
    "n_executed", "t_outcome_known_ps", "failure_with_action", "attack_active", "n_decided",
    "n_exposed_requests", "attacker_uids_executed", "active_and_executed",
})


def make_windows(t_end_ps: int, width_ps: int, stride_ps: int) -> pd.DataFrame:
    """Full-width windows starting at 0 every ``stride_ps`` until the horizon ``[0, t_end_ps)`` is covered.

    The last window may extend past ``t_end_ps`` (nothing happens there); no window is truncated, so
    every window has the same width and features computed on them are comparable.
    """
    t_end_ps, width_ps, stride_ps = int(t_end_ps), int(width_ps), int(stride_ps)
    if width_ps <= 0 or stride_ps <= 0:
        raise ValueError("width_ps and stride_ps must be positive")
    if t_end_ps <= 0:
        starts = np.zeros(0, dtype=np.int64)
    else:
        n = max(1, -(-(t_end_ps - width_ps) // stride_ps) + 1)   # ceil((t_end - W)/stride) + 1
        starts = np.arange(n, dtype=np.int64) * stride_ps
    ends = starts + width_ps
    return pd.DataFrame({"window_id": np.arange(len(starts), dtype=np.int64), "t_start_ps": starts,
                         "t_end_ps": ends, "t_decision_ps": ends.copy(),
                         "stride_ps": np.full(len(starts), stride_ps, dtype=np.int64)})


# ---------------------------------------------------------------------------------------------
# Normalisation helpers
# ---------------------------------------------------------------------------------------------
def _missing(x) -> bool:
    return x is None or (isinstance(x, float) and np.isnan(x)) or x is pd.NA or x is pd.NaT


def node_key(x):
    """Graph index of a node given as ``"n12"``, ``"12"`` or ``12``; other strings are kept as-is."""
    if _missing(x):
        return None
    if isinstance(x, (bool, np.bool_)):
        raise TypeError(f"not a node id: {x!r}")
    if isinstance(x, (int, np.integer)):
        return int(x)
    if isinstance(x, (float, np.floating)) and float(x).is_integer():
        return int(x)
    s = str(x).strip()
    if s[:1] == "n" and s[1:].lstrip("-").isdigit():
        return int(s[1:])
    if s.lstrip("-").isdigit():
        return int(s)
    return s


def parse_route(route) -> list | None:
    """``"0-1-2"`` or a sequence -> list of node keys; ``None`` when there is no route."""
    if _missing(route):
        return None
    if isinstance(route, str):
        return [node_key(p) for p in route.split("-") if p != ""] if route else None
    return [node_key(p) for p in route]


def _key_set(targets) -> frozenset:
    if _missing(targets):
        return frozenset()
    if isinstance(targets, str):
        return frozenset(node_key(p) for p in targets.split(",") if p.strip())
    if isinstance(targets, (Iterable, np.ndarray)) and not isinstance(targets, (bytes,)):
        return frozenset(node_key(p) for p in targets if not _missing(p))
    return frozenset({node_key(targets)})


def _flag(series: pd.Series) -> np.ndarray:
    """True only where the value is True (``None``/NaN/False -> False)."""
    return series.eq(True).fillna(False).to_numpy(dtype=bool)


def _col(df: pd.DataFrame, name: str) -> pd.Series:
    return df[name] if name in df.columns else pd.Series([None] * len(df), index=df.index, dtype=object)


def _attackers(truth: pd.DataFrame | None) -> list[dict]:
    """One dict per attacker: key, uid, role ('src'|'dst'|'either'|'all'), targets, t_on, t_off."""
    if truth is None or len(truth) == 0:
        return []
    ncol = next((c for c in NODE_COLUMNS if c in truth.columns), None)
    if ncol is None:
        if "node_uid" not in truth.columns:
            raise ValueError("truth table needs a node column (one of %s, or node_uid)" % (NODE_COLUMNS,))
        ncol = "node_uid"
    out = []
    for _, row in truth.iterrows():
        if "is_attacker" in truth.columns and (_missing(row["is_attacker"]) or not bool(row["is_attacker"])):
            continue
        key = node_key(row[ncol])
        uid = row["node_uid"] if "node_uid" in truth.columns and not _missing(row["node_uid"]) else key
        role_raw = None
        for c in ("target_role", "target_mode"):
            if c in truth.columns and not _missing(row[c]):
                role_raw = str(row[c]).lower()
                break
        role = _ROLE_ALIASES.get(role_raw or "initiator")
        if role is None:
            raise ValueError(f"unknown target role/mode {role_raw!r}")
        if "targeted" in truth.columns and not _missing(row["targeted"]) and not bool(row["targeted"]):
            role = "all"
        t_on = row["t_on_ps"] if "t_on_ps" in truth.columns else None
        t_off = row["t_off_ps"] if "t_off_ps" in truth.columns else None
        out.append(dict(key=key, uid=uid, role=role,
                        targets=_key_set(row["targets"]) if "targets" in truth.columns else frozenset(),
                        t_on=0 if _missing(t_on) else int(t_on), t_off=_INF if _missing(t_off) else int(t_off)))
    return out


def _exposing(attackers: list[dict], route: list | None, src, dst) -> list[dict]:
    if not route or len(route) < 3:
        return []
    interior = set(route[1:-1])
    hits = []
    for a in attackers:
        if a["key"] not in interior:
            continue
        r = a["role"]
        if (r == "all" or (r == "src" and src in a["targets"]) or (r == "dst" and dst in a["targets"])
                or (r == "either" and (src in a["targets"] or dst in a["targets"]))):
            hits.append(a)
    return hits


def _sorted_uids(uids) -> list:
    return sorted(set(uids), key=lambda u: (str(type(u)), u))


# ---------------------------------------------------------------------------------------------
# Request labels
# ---------------------------------------------------------------------------------------------
def request_labels(events: pd.DataFrame, truth: pd.DataFrame | None) -> pd.DataFrame:
    """One row per request (sorted by ``request_id``).

    Columns: ``request_id``, ``t_issue_ps``, ``src``, ``dst``, ``route``, ``exposure`` (route interior holds
    an attacker whose target condition holds; independent of the attack epoch), ``exposure_in_epoch``
    (same, restricted to attackers whose epoch ``[t_on, t_off)`` contains ``t_issue_ps``),
    ``exposed_attacker_uids``, ``action_decided`` / ``action_executed`` (any G0 ``SWAP`` of the request
    with ``g0_decided`` / ``g0_executed``), ``n_executed``, ``outcome`` (true outcome:
    ``g0_outcome_true`` of ``OUTCOME_KNOWN``, else its ``outcome``), ``t_outcome_known_ps`` (G0 instant
    at which the request's origin learns the outcome; **not** a decision instant: the controller sees it
    only at the ``t_available_ps`` of the G1 ``OUTCOME_KNOWN`` row, which adds propagation and collection
    delay, so request-level tasks decide at that ``t_available_ps`` -- ``t_outcome_available`` of
    ``docs/ids/03_labels_observability.md`` §4), ``failure_with_action`` (outcome known, != SUCCESS, and
    executed).
    """
    attackers = _attackers(truth)
    kind = _col(events, "kind").astype(object)
    rid_all = _col(events, "request_id")

    issued = events[kind.eq("REQUEST_ISSUED").to_numpy()]
    issued = issued[~issued["request_id"].isna()].sort_values("t_ps", kind="stable") if len(issued) else issued
    info: dict[int, dict] = {}
    for _, row in issued.iterrows():
        rid = int(row["request_id"])
        if rid not in info:
            info[rid] = dict(t_issue_ps=int(row["t_ps"]), src=row.get("src"), dst=row.get("dst"),
                             route=row.get("route"))
    rids = sorted(set(info) | {int(r) for r in rid_all.dropna().unique()})

    swaps = events[kind.eq("SWAP").to_numpy()]
    swaps = swaps[~swaps["request_id"].isna()] if len(swaps) else swaps
    dec = {}
    exe = {}
    if len(swaps):
        srid = swaps["request_id"].astype(np.int64).to_numpy()
        for r, d, e in zip(srid, _flag(_col(swaps, "g0_decided")), _flag(_col(swaps, "g0_executed"))):
            dec[r] = dec.get(r, False) or bool(d)
            exe[r] = exe.get(r, 0) + int(e)

    known = events[kind.eq("OUTCOME_KNOWN").to_numpy()]
    known = known[~known["request_id"].isna()].sort_values("t_ps", kind="stable") if len(known) else known
    outcome: dict[int, tuple] = {}
    for _, row in known.iterrows():
        rid = int(row["request_id"])
        if rid in outcome:
            continue
        true = row.get("g0_outcome_true")
        outcome[rid] = (row.get("outcome") if _missing(true) else true, int(row["t_ps"]))

    rows = []
    for rid in rids:
        i = info.get(rid, {})
        src, dst = node_key(i.get("src")), node_key(i.get("dst"))
        route = parse_route(i.get("route"))
        t_issue = i.get("t_issue_ps")
        hits = _exposing(attackers, route, src, dst)
        hits_epoch = [a for a in hits if t_issue is not None and a["t_on"] <= t_issue < a["t_off"]]
        oc, t_known = outcome.get(rid, (None, None))
        n_exe = exe.get(rid, 0)
        rows.append(dict(request_id=rid, t_issue_ps=t_issue, src=src, dst=dst,
                         route=None if route is None else "-".join(map(str, route)),
                         exposure=bool(hits), exposure_in_epoch=bool(hits_epoch),
                         exposed_attacker_uids=_sorted_uids(a["uid"] for a in hits),
                         action_decided=bool(dec.get(rid, False)), action_executed=n_exe > 0,
                         n_executed=n_exe, outcome=oc, t_outcome_known_ps=t_known,
                         failure_with_action=bool(oc is not None and oc not in FAILURE_OUTCOMES_EXCLUDED
                                                  and n_exe > 0)))
    cols = ["request_id", "t_issue_ps", "src", "dst", "route", "exposure", "exposure_in_epoch",
            "exposed_attacker_uids", "action_decided", "action_executed", "n_executed", "outcome",
            "t_outcome_known_ps", "failure_with_action"]
    df = pd.DataFrame(rows, columns=cols)
    for c in ("t_issue_ps", "t_outcome_known_ps"):
        df[c] = df[c].astype("Int64")
    df["request_id"] = df["request_id"].astype(np.int64)
    df["n_executed"] = df["n_executed"].astype(np.int64)
    return df


# ---------------------------------------------------------------------------------------------
# Window labels
# ---------------------------------------------------------------------------------------------
def _epochs(schedule, attackers: list[dict], has_truth: bool) -> list[tuple[int, int]]:
    """Attack epochs as half-open intervals. ``schedule``: None (from truth), (t_on, t_off) or a list of them.

    A truth table with no attacker means no policy is enabled anywhere: no epoch, whatever the schedule.
    """
    if has_truth and not attackers:
        return []
    if schedule is None:
        return [(a["t_on"], a["t_off"]) for a in attackers]
    if isinstance(schedule, tuple) and len(schedule) == 2 and not isinstance(schedule[0], (tuple, list)):
        schedule = [schedule]
    return [(0 if _missing(on) else int(on), _INF if _missing(off) else int(off)) for on, off in schedule]


def window_labels(events: pd.DataFrame, truth: pd.DataFrame | None, windows: pd.DataFrame,
                  schedule: tuple | Sequence[tuple] | None = None) -> pd.DataFrame:
    """Per-window labels over ``[t_start_ps, t_end_ps)``.

    Columns: ``window_id``, ``t_start_ps``, ``t_end_ps``, ``t_decision_ps``, ``attack_active`` (window
    overlaps an attack epoch; epochs from ``schedule`` or, if None, from the truth table's
    ``t_on_ps``/``t_off_ps``; no attacker and no schedule => never active), ``n_decided`` /
    ``n_executed`` (G0 ``SWAP`` events in the window with ``g0_decided`` / ``g0_executed``),
    ``n_exposed_requests`` (requests issued in the window with ``exposure``), ``attacker_uids_executed``
    (sorted uids of the nodes that executed in the window) and ``active_and_executed`` (task T1 label).
    """
    attackers = _attackers(truth)
    uid_of = {a["key"]: a["uid"] for a in attackers}
    epochs = _epochs(schedule, attackers, truth is not None)
    kind = _col(events, "kind").astype(object)

    swaps = events[kind.eq("SWAP").to_numpy()]
    s_t = swaps["t_ps"].to_numpy(dtype=np.int64) if len(swaps) else np.zeros(0, dtype=np.int64)
    s_dec = _flag(_col(swaps, "g0_decided"))
    s_exe = _flag(_col(swaps, "g0_executed"))
    s_uid = [uid_of.get(node_key(n), node_key(n)) for n in _col(swaps, "node")]

    req = request_labels(events, truth)
    req = req[req["exposure"] & req["t_issue_ps"].notna()]
    r_t = req["t_issue_ps"].to_numpy(dtype=np.int64)

    rows = []
    for w in windows.itertuples(index=False):
        t0, t1 = int(w.t_start_ps), int(w.t_end_ps)
        t_dec = int(getattr(w, "t_decision_ps", t1))
        in_w = (s_t >= t0) & (s_t < t1)
        exe_w = in_w & s_exe
        rows.append(dict(window_id=int(w.window_id), t_start_ps=t0, t_end_ps=t1, t_decision_ps=t_dec,
                         attack_active=any(on < t1 and t0 < off for on, off in epochs),
                         n_decided=int(np.count_nonzero(in_w & s_dec)), n_executed=int(np.count_nonzero(exe_w)),
                         n_exposed_requests=int(np.count_nonzero((r_t >= t0) & (r_t < t1))),
                         attacker_uids_executed=_sorted_uids(s_uid[i] for i in np.flatnonzero(exe_w))))
    cols = ["window_id", "t_start_ps", "t_end_ps", "t_decision_ps", "attack_active", "n_decided",
            "n_executed", "n_exposed_requests", "attacker_uids_executed"]
    df = pd.DataFrame(rows, columns=cols)
    for c in ("window_id", "t_start_ps", "t_end_ps", "t_decision_ps", "n_decided", "n_executed",
              "n_exposed_requests"):
        df[c] = df[c].astype(np.int64)
    df["attack_active"] = df["attack_active"].astype(bool)
    df["active_and_executed"] = df["attack_active"] & (df["n_executed"] > 0)
    return df
