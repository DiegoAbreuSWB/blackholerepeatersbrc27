"""Decision policy of the controller: alarm, localization, diagnosis by route, avoid rule, verification.

At every decision instant t (every ``step_ps``) the policy reads only the evidence store (messages received
strictly before t) and runs the incident state machine below. Every transition is logged with its reason.

* **Alarm.** Statistic of stream e = maximum GLR over all candidates on the trailing window (t - W, t). The view's
  streams are fused by a union rule: an alarm is raised when any stream's statistic reaches its own threshold
  tau_e; the thresholds are calibrated jointly on clean hours so that the *union* gives at most the false-alarm
  budget (docs/sbrc/02_protocol.md). An incident opens on a rising edge of the union alarm, with
  ``lo = t_alarm - W``.
* **Localization** (state LOCALIZING / DIAGNOSING). Each stream of the view localizes on the evidence accumulated
  in (lo, t): suspect set = candidates within chi2_1(0.95) of the maximum GLR (:func:`qra.benchmark.inference.
  localize`). A localization is *actionable* when its maximum GLR is >= tau_e and its suspect set holds exactly one
  node. When several streams are actionable, the largest GLR / tau_e wins.
* **Scope.** If the best hypothesis of the suspect node is selective, (v, s) with selectivity
  GLR(v, s) - GLR(v, *) >= ``selectivity_min``, the rule applies to source s; otherwise to every source.
* **Diagnosis.** If the suspect set holds 2-3 nodes (or an exact tie) and ``diagnose`` is on, the controller asks
  the implicated source to use, for its next requests, routes that contain exactly one of the two leading
  suspects (alternating), within ``diag_max_requests`` requests and ``diag_max_ps``. No new probe traffic: the
  source's own requests are rerouted.
* **Rule.** ``ROUTE_RULE(avoid v, scope)`` to every source in scope; the source installs it, routes new requests
  on the shortest path that avoids every avoided node (requests already reserved keep their path) and answers
  ``RULE_ACK``. The rule is *verified* when a PATH_CONFIRMED of a request issued under the rule, from a source in
  scope, shows a path without v.
* **Verification.** After the rule, the incident stays open ``verify_hold_ps`` and then closes; a wrong first
  suspect can only be corrected by a later incident, after re-baselining (at most ``max_rules`` rules per run).
* **Re-baselining.** A rule changes the traffic pattern (rerouted requests load other repeaters), so every statistic
  and localization after a rule uses only evidence available after the last rule was issued, window and reference
  alike (``ref_from``), and a stream gives no evidence until >= 30 post-rule items precede its window (settling).
  Decided in pilots 2b/2c, where post-rule outcomes compared with the pre-rule reference, and then post-rule windows
  compared with a too short reference, accused innocent repeaters. A diagnosis by route does not re-baseline (its
  purpose is to compare the separating routes against the healthy reference).
* **Give-up.** An incident without an actionable localization after ``incident_timeout_ps`` is closed with reason
  ``no_actionable_localization``.

Modes: ``respond`` sends commands; ``monitor`` runs the same machine but only logs what it would send (paired
no-response arm); ``oracle`` takes no decision (the plane installs the oracle rule at the attack onset).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import networkx as nx
import numpy as np

from ..benchmark import inference as inf
from ..framework import topologies
from .detector import EvidenceStore

MODES = ("monitor", "respond", "oracle")
VIEWS = {"full": ("outcome", "report", "parity"), "norep": ("outcome", "parity"), "e2e": ("outcome",),
         "rep": ("report",), "qnt": ("parity",)}
PS = 10**12


@dataclass
class PolicyConfig:
    mode: str = "monitor"
    view: str = "full"
    thresholds: dict = field(default_factory=lambda: {"outcome": 1e9, "report": 1e9, "parity": 1e9})
    window_ps: int = 60 * PS
    step_ps: int = 1 * PS
    margin: float = inf.CHI2_1_95
    max_set: int = 3
    selectivity_min: float = inf.CHI2_1_95
    diagnose: bool = True
    diag_max_requests: int = 30
    diag_max_ps: int = 120 * PS
    diag_max_stretch: int = 2
    incident_timeout_ps: int = 240 * PS
    verify_hold_ps: int = 120 * PS
    max_rules: int = 3

    def __post_init__(self):
        if self.mode not in MODES:
            raise ValueError(f"mode must be one of {MODES}, got {self.mode!r}")
        if self.view not in VIEWS:
            raise ValueError(f"view must be one of {tuple(VIEWS)}, got {self.view!r}")
        missing = [s for s in VIEWS[self.view] if s not in self.thresholds]
        if missing:
            raise ValueError(f"thresholds missing for streams {missing}")

    @property
    def streams(self) -> tuple:
        return VIEWS[self.view]


@dataclass
class Incident:
    iid: int
    t_alarm: int
    lo: int
    state: str = "LOCALIZING"        # LOCALIZING | DIAGNOSING | ACTED | CLOSED
    t_diag: int | None = None
    diag: tuple | None = None         # (source, a, b)
    t_rule: int | None = None
    lo_after_rule: int | None = None
    rules: list = field(default_factory=list)
    reason: str = ""


class Policy:
    def __init__(self, cfg: PolicyConfig, store: EvidenceStore, graph: nx.Graph, send):
        """``send(kind, receiver, payload)`` dispatches a command (the plane decides whether it is really sent)."""
        self.cfg = cfg
        self.store = store
        self.graph = graph
        self.send = send
        self.incident: Incident | None = None
        self.incidents: list[Incident] = []
        self.prev_alarm = False
        self.avoided: dict = {}           # (node, scope) -> rule_id for rules already issued
        self.n_rules = 0
        self.t_reset: int | None = None   # last rule issued: references restart there (re-baselining)
        self.epochs: list[dict] = []
        self.actions: list[dict] = []
        self._next_rule = 0

    # -- logging -----------------------------------------------------------------------------------
    def _act(self, t, action, **kw):
        row = dict(t_ps=int(t), action=action, incident=self.incident.iid if self.incident else None)
        row.update(kw)
        self.actions.append(row)

    # -- main step ---------------------------------------------------------------------------------
    def step(self, t: int) -> None:
        cfg = self.cfg
        stats = {s: self.store.stat(s, t, cfg.window_ps, self.t_reset) for s in cfg.streams}
        flags = {s: stats[s] >= cfg.thresholds[s] for s in cfg.streams}
        alarm = any(flags.values())
        rising = alarm and not self.prev_alarm
        self.prev_alarm = alarm
        row = dict(t_ps=int(t), alarm=alarm, rising=rising)
        for s in ("outcome", "report", "parity"):
            row[f"stat_{s}"] = stats.get(s, np.nan)
        if cfg.mode == "oracle":
            self.epochs.append(row)
            return
        if self.incident is None and rising:
            self.incident = Incident(len(self.incidents), int(t), int(t - cfg.window_ps))
            self.incidents.append(self.incident)
            self._act(t, "alarm", streams=",".join(s for s in cfg.streams if flags[s]),
                      glr=max(stats[s] / cfg.thresholds[s] for s in cfg.streams))
        inc = self.incident
        row["incident"] = inc.iid if inc else None
        row["state"] = inc.state if inc else None
        self.epochs.append(row)
        if inc is None:
            return
        if inc.state in ("LOCALIZING", "DIAGNOSING"):
            self._localize(t, inc)
        elif inc.state == "ACTED":
            self._after_rule(t, inc)

    # -- localization ------------------------------------------------------------------------------
    def _localizations(self, lo: int, t: int) -> list:
        out = []
        for s in self.cfg.streams:
            loc, g = self.store.localize(s, lo, t, self.cfg.thresholds[s], self.cfg.margin, self.cfg.max_set,
                                         ref_from=self.t_reset)
            out.append((s, loc, g))
        return out

    def _scope(self, g: np.ndarray, node) -> tuple:
        sel, src = self.store.selectivity(g, node)
        if src is not None and sel >= self.cfg.selectivity_min:
            return src, sel
        return "all", sel

    def _localize(self, t: int, inc: Incident) -> None:
        cfg = self.cfg
        locs = self._localizations(inc.lo, t)
        actionable = [(loc.max_glr / cfg.thresholds[s], s, loc, g) for s, loc, g in locs
                      if not loc.abstain and len(loc.suspects) == 1 and loc.max_glr >= cfg.thresholds[s]]
        if actionable:
            _, s, loc, g = max(actionable, key=lambda x: (x[0], x[1]))
            node = loc.top_node
            scope, sel = self._scope(g, node)
            self._act(t, "localized", stream=s, node=node, scope=scope, selectivity=sel, glr=loc.max_glr,
                      suspects=_fmt(loc.suspects))
            self._issue_rule(t, inc, node, scope, s, loc)
            return
        ambiguous = [(s, loc, g) for s, loc, g in locs if loc.max_glr >= cfg.thresholds[s]
                     and len(loc.suspects) >= 2 and loc.reason in ("ok", "tie")]
        if ambiguous and cfg.diagnose and inc.state == "LOCALIZING":
            s, loc, g = max(ambiguous, key=lambda x: x[1].max_glr / cfg.thresholds[x[0]])
            a, b = loc.suspects[0], loc.suspects[1]
            src = self._implicated_source(g, loc.suspects)
            routes = self._separating(src, a, b) if src is not None else {}
            if routes:
                inc.state = "DIAGNOSING"
                inc.t_diag = int(t)
                inc.diag = (src, a, b)
                self._act(t, "diagnose", stream=s, node=a, other=b, scope=src, suspects=_fmt(loc.suspects),
                          glr=loc.max_glr, n_routes=sum(len(v) for v in routes.values()))
                self.send("ROUTE_DIAG", src, dict(diag_id=inc.iid, a=a, b=b, routes=routes,
                                                  max_requests=cfg.diag_max_requests,
                                                  until_ps=int(t + cfg.diag_max_ps)))
                return
            self._note(t, inc, "ambiguous_no_separating_route" if src is not None else "ambiguous_no_source")
        elif ambiguous:
            self._note(t, inc, "ambiguous_waiting")
        else:
            reasons = sorted({loc.reason for _, loc, _ in locs})
            self._note(t, inc, "no_actionable:" + "+".join(reasons))
        if t - inc.t_alarm >= cfg.incident_timeout_ps:
            self._close(t, inc, "no_actionable_localization")

    def _note(self, t, inc, reason):
        if inc.reason != reason:          # log reason changes only
            inc.reason = reason
            self._act(t, "waiting", reason=reason)

    def _implicated_source(self, g, suspects):
        """Source of the best selective hypothesis among the suspects (None if the best is non-selective)."""
        best, src = -np.inf, None
        for v in suspects:
            sel, s = self.store.selectivity(g, v)
            if s is not None and sel >= self.cfg.selectivity_min:
                j = self.store.idx.get(("sel", v, s))
                if g[j] > best:
                    best, src = float(g[j]), s
        return src

    def _separating(self, src, a, b) -> dict:
        """{dst: [route with exactly one of a, b as interior node, ...]} for ``src`` (stretch <= diag_max_stretch),
        avoiding nodes already avoided for this source; the shortest a-only and b-only route per destination."""
        avoid = {v for (v, sc) in self.avoided if sc in ("all", src)}
        g = self.graph.subgraph([v for v in self.graph.nodes if v not in avoid or v == src])
        out = {}
        for d in sorted(self.graph.nodes):
            if d == src or d not in g or not nx.has_path(g, src, d):
                continue
            sp = nx.shortest_path_length(g, src, d)
            if sp < 2:
                continue
            best = {}
            for p in nx.shortest_simple_paths(g, src, d):
                if len(p) - 1 > sp + self.cfg.diag_max_stretch:
                    break
                inner = set(topologies.interior_nodes(p))
                key = "a" if (a in inner and b not in inner) else "b" if (b in inner and a not in inner) else None
                if key and key not in best:
                    best[key] = list(p)
                if len(best) == 2:
                    break
            if best:
                out[d] = [best[k] for k in sorted(best)]
        return out

    # -- rules ---------------------------------------------------------------------------------------
    def _issue_rule(self, t, inc: Incident, node, scope, stream, loc) -> None:
        cfg = self.cfg
        if (node, scope) in self.avoided or (node, "all") in self.avoided:
            self._note(t, inc, "already_avoided")
            return
        if self.n_rules >= cfg.max_rules:
            self._close(t, inc, "max_rules")
            return
        rid = self._next_rule
        self._next_rule += 1
        self.n_rules += 1
        self.avoided[(node, scope)] = rid
        inc.rules.append(rid)
        inc.t_rule = int(t)
        inc.lo_after_rule = int(t)
        self.t_reset = int(t)
        inc.state = "ACTED"
        sources = sorted(v for v in self.graph.nodes if v != node) if scope == "all" else [scope]
        self._act(t, "rule", node=node, scope=scope, stream=stream, rule_id=rid, glr=loc.max_glr,
                  n_sources=len(sources))
        for s in sources:
            self.send("ROUTE_RULE", s, dict(rule_id=rid, avoid=node, scope=scope))

    def _after_rule(self, t: int, inc: Incident) -> None:
        """Verification hold: the incident stays open ``verify_hold_ps`` after its rule, then closes and re-arms. A
        further rule can only come from a new incident, once the statistics have re-baselined (settling)."""
        if t - inc.t_rule >= self.cfg.verify_hold_ps:
            self._close(t, inc, "verified_hold_elapsed")

    def _close(self, t, inc: Incident, reason: str) -> None:
        inc.state = "CLOSED"
        inc.reason = reason
        self._act(t, "close", reason=reason)
        self.incident = None
        # re-arm: a statistic still above its threshold opens a new incident at the next instant (otherwise an
        # incident that gave up during a sustained alarm would never be followed by another one)
        self.prev_alarm = False


def _fmt(nodes) -> str:
    return ",".join(str(v) for v in nodes)
