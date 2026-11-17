"""Detectors of the benchmark: score series at decision instants, using only available observations.

:class:`ScenarioEngine` takes one scenario's :class:`~qra.benchmark.data.Observations` (full joint view; each method
reads only the parts of its own view) and computes, at decision instants ``t_k = k * step`` (ps):

* GLR scans (:mod:`qra.benchmark.inference`) over a trailing window ``W``: ``glr_quantum`` (parities),
  ``glr_endpoint`` (request outcomes), ``glr_ctrl`` (node self-reports), ``glr_joint`` (outcomes + parities),
  ``glr_joint_full`` (reports + parities). Score = maximum GLR over all candidates (anomaly detection); the
  per-candidate GLRs are kept for localization and attribution.
* sequential baselines on running (causal) baselines: ``fail_rate_agg`` (aggregate failure z-score, endpoint),
  ``cusum_src`` / ``ewma_src`` (failure per source, endpoint), ``cusum_node_src`` / ``ewma_node_src`` (self-reported
  swap failure per node x source, ctrl_full), ``parity_cusum_src`` (parity disagreement per source, quantum),
  ``qst_agg`` (aggregate parity disagreement z-score, quantum), ``route_anom`` (parity disagreement per route,
  quantum; also a localization baseline by route intersection), ``const`` (never alarms).
* window feature vectors for the learned detectors (:func:`window_features`).

A row is used at t only if its availability instant is <= t; adding later rows never changes earlier scores
(``tests/test_bench_detectors.py``).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from . import inference as inf
from .data import FAIL_OUTCOMES, PS, Observations

METHOD_VIEW = {
    "const": "endpoint", "fail_rate_agg": "endpoint", "cusum_src": "endpoint", "ewma_src": "endpoint",
    "glr_endpoint": "endpoint", "cusum_node_src": "ctrl_full", "ewma_node_src": "ctrl_full", "glr_ctrl": "ctrl_full",
    "qst_agg": "quantum", "parity_cusum_src": "quantum", "route_anom": "quantum", "glr_quantum": "quantum",
    "glr_joint": "joint", "glr_joint_full": "joint_full",
}
GLR_PARTS = {"glr_quantum": ("parity",), "glr_endpoint": ("outcome",), "glr_ctrl": ("report",),
             "glr_joint": ("outcome", "parity"), "glr_joint_full": ("report", "parity")}
MIN_REFERENCE = 30
LOCALIZERS = ("glr_quantum", "glr_endpoint", "glr_ctrl", "glr_joint", "glr_joint_full", "route_anom",
              "node_report_rate")


def decision_times(t_end: int, step_ps: int) -> np.ndarray:
    return np.arange(step_ps, t_end + step_ps, step_ps, dtype=np.int64)


@dataclass
class GLRState:
    times: np.ndarray
    glr: dict = field(default_factory=dict)        # method -> (T, C) per-candidate GLR
    theta: dict = field(default_factory=dict)      # evidence -> (T, C) kappa_hat / delta_hat


class ScenarioEngine:
    def __init__(self, obs: Observations, window_ps: int, step_ps: int, links: bool = True):
        self.obs = obs
        self.W = int(window_ps)
        self.step = int(step_ps)
        self.times = decision_times(obs.t_end, self.step)
        rq = obs.requests
        self.cands = inf.build_candidates(rq.route.tolist(), rq.src.tolist(), links=links)
        # evidence tables -------------------------------------------------------------------
        par = obs.parities
        self.par = par.reset_index(drop=True)
        out = rq[(rq.hops >= 2) & rq.outcome.notna() & ~rq.outcome.isin(["REJECTED", "NO_ROUTE"])]
        out = out.assign(y=out.outcome.isin(FAIL_OUTCOMES).astype("int64"), t_avail=out.t_out.astype("int64"))
        self.out = out.sort_values("t_avail", kind="stable").reset_index(drop=True)
        self.rep = obs.reports.assign(y=(~obs.reports.ok.astype(bool)).astype("int64")).reset_index(drop=True)
        self.memb = {
            "parity": inf.membership(self.par, self.cands, "parity") if len(self.par) else np.zeros((0, len(self.cands.keys)), np.float32),
            "outcome": inf.membership(self.out, self.cands, "outcome") if len(self.out) else np.zeros((0, len(self.cands.keys)), np.float32),
            "report": inf.membership(self.rep, self.cands, "report") if len(self.rep) else np.zeros((0, len(self.cands.keys)), np.float32),
        }
        self._glr: GLRState | None = None

    # -- GLR scans ---------------------------------------------------------------------------
    @staticmethod
    def _reference(t_avail: np.ndarray, t: int, lo: int) -> np.ndarray:
        """Baseline reference: the evidence available before the window when there is enough of it (>= 30 items),
        so an effect inside the window does not contaminate its own baseline; else all evidence available at t."""
        pre = t_avail <= lo
        return pre if pre.sum() >= MIN_REFERENCE else t_avail <= t

    def _arrays(self) -> dict:
        """Numpy copies of the evidence columns used by the GLR scan (pandas column access is slow per instant)."""
        if getattr(self, "_arr", None) is None:
            p, o, r = self.par, self.out, self.rep
            self._arr = {
                "p_t": p.t_avail.to_numpy(), "p_hops": p.hops.to_numpy(), "p_basis": p.basis.to_numpy(),
                "p_agree": p.agree.to_numpy(),
                "o_t": o.t_avail.to_numpy(), "o_hops": o.hops.to_numpy(), "o_y": o.y.to_numpy(),
                "r_t": r.t_avail.to_numpy(), "r_y": r.y.to_numpy(),
            }
        return self._arr

    def _glr_at(self, t: int) -> dict:
        return self.glr_interval(t - self.W, t)

    def glr_interval(self, lo: int, t: int) -> dict:
        """Per-candidate GLR of each evidence kind on the items available in (lo, t] (reference: items available
        at ``lo`` when >= 30, else all available at t). The trailing-window scan is ``lo = t - W``; localization
        after an alarm accumulates from a fixed ``lo`` (:meth:`localize_interval`). {evidence: (glr, theta)}."""
        res = {}
        A = self._arrays()
        # parities
        if len(self.par):
            ta = A["p_t"]
            win = (ta <= t) & (ta > lo)
            if win.any():
                ref = self._reference(ta, t, lo)
                lam0 = inf.parity_baseline(A["p_hops"][ref], A["p_basis"][ref], A["p_agree"][ref],
                                           A["p_hops"][win], A["p_basis"][win])
                a = np.where(A["p_agree"][win] == 1, 1.0, -1.0) * lam0
                res["parity"] = inf.glr_parity(a, self.memb["parity"][win])
        if len(self.out):
            ta = A["o_t"]
            win = (ta <= t) & (ta > lo)
            if win.any():
                ref = self._reference(ta, t, lo)
                p0 = inf.rate_baseline(A["o_hops"][ref], A["o_y"][ref], A["o_hops"][win])
                res["outcome"] = inf.glr_failure(A["o_y"][win].astype(float), p0, self.memb["outcome"][win])
        if len(self.rep):
            ta = A["r_t"]
            win = (ta <= t) & (ta > lo)
            if win.any():
                ref = self._reference(ta, t, lo)
                p0 = inf.rate_baseline(np.zeros(int(ref.sum())), A["r_y"][ref], np.zeros(int(win.sum())))
                res["report"] = inf.glr_failure(A["r_y"][win].astype(float), p0, self.memb["report"][win])
        return res

    def glr_state(self) -> GLRState:
        if self._glr is not None:
            return self._glr
        C = len(self.cands.keys)
        T = len(self.times)
        per = {e: np.zeros((T, C)) for e in ("parity", "outcome", "report")}
        theta = {"parity": np.ones((T, C)), "outcome": np.zeros((T, C)), "report": np.zeros((T, C))}
        for k, t in enumerate(self.times):
            for e, (g, th) in self._glr_at(int(t)).items():
                per[e][k] = g
                theta[e][k] = th
        st = GLRState(self.times, theta=theta)
        for m, parts in GLR_PARTS.items():
            st.glr[m] = sum(per[e] for e in parts)
        self._glr = st
        return st

    # -- sequential baselines -------------------------------------------------------------------
    def _running_rate(self, y: np.ndarray, group: np.ndarray | None = None) -> np.ndarray:
        """Causal baseline before each item: Jeffreys-smoothed mean of the previous items (same group if >= 5)."""
        p0 = np.empty(len(y))
        pooled_n = pooled_k = 0
        gn: dict = {}
        gk: dict = {}
        for i, yi in enumerate(y):
            g = None if group is None else group[i]
            n_g = gn.get(g, 0)
            p0[i] = ((gk.get(g, 0) + 0.5) / (n_g + 1) if group is not None and n_g >= 5
                     else (pooled_k + 0.5) / (pooled_n + 1))
            pooled_n += 1
            pooled_k += yi
            gn[g] = n_g + 1
            gk[g] = gk.get(g, 0) + yi
        return np.clip(p0, 0.002, 0.98)

    def _series_from_items(self, t_item: np.ndarray, value: np.ndarray, reduce_max: bool = True) -> np.ndarray:
        """Score at each decision time = value of the last item available at that time (0 before any)."""
        idx = np.searchsorted(t_item, self.times, side="right") - 1
        out = np.where(idx >= 0, value[np.clip(idx, 0, None)] if len(value) else 0.0, 0.0)
        return out.astype(float)

    def _cusum(self, t_item, y, keys, p0, shift=0.5):
        p1 = p0 + (1 - p0) * shift
        llr = np.where(y == 1, np.log(p1 / p0), np.log((1 - p1) / (1 - p0)))
        state: dict = {}
        best = np.zeros(len(y))
        cur_max = 0.0
        for i, (k, l) in enumerate(zip(keys, llr)):
            s = max(0.0, state.get(k, 0.0) + l)
            state[k] = s
            cur_max = max(state.values()) if s < cur_max else s
            best[i] = cur_max
        return self._series_from_items(t_item, best)

    def _ewma(self, t_item, y, keys, p0, lam=0.1):
        state: dict = {}
        best = np.zeros(len(y))
        for i, (k, yi, pi) in enumerate(zip(keys, y, p0)):
            e = (1 - lam) * state.get(k, 0.0) + lam * (yi - pi)
            state[k] = e
            sd = np.sqrt(pi * (1 - pi) * lam / (2 - lam))
            best[i] = max((v / sd) for v in state.values()) if state else 0.0
        return self._series_from_items(t_item, best)

    def _window_z(self, t_item, y, p0):
        """Aggregate z-score of failures in the trailing window against the causal baseline of each item."""
        out = np.zeros(len(self.times))
        for k, t in enumerate(self.times):
            m = (t_item <= t) & (t_item > t - self.W)
            if m.sum():
                e = p0[m]
                out[k] = (y[m].sum() - e.sum()) / np.sqrt(max((e * (1 - e)).sum(), 1e-9))
        return out

    def series(self, method: str) -> np.ndarray:
        if method == "const":
            return np.zeros(len(self.times))
        if method in GLR_PARTS:
            return self.glr_state().glr[method].max(axis=1) if len(self.cands.keys) else np.zeros(len(self.times))
        o, r, p = self.out, self.rep, self.par
        if method in ("fail_rate_agg", "cusum_src", "ewma_src"):
            if not len(o):
                return np.zeros(len(self.times))
            t_i, y = o.t_avail.to_numpy(), o.y.to_numpy()
            p0 = self._running_rate(y, o.hops.to_numpy())
            if method == "fail_rate_agg":
                return self._window_z(t_i, y, p0)
            keys = o.src.to_numpy()
            return self._cusum(t_i, y, keys, p0) if method == "cusum_src" else self._ewma(t_i, y, keys, p0)
        if method in ("cusum_node_src", "ewma_node_src"):
            if not len(r):
                return np.zeros(len(self.times))
            t_i, y = r.t_avail.to_numpy(), r.y.to_numpy()
            p0 = self._running_rate(y)
            keys = list(zip(r.node, r.src))
            return self._cusum(t_i, y, keys, p0) if method == "cusum_node_src" else self._ewma(t_i, y, keys, p0)
        if method in ("qst_agg", "parity_cusum_src", "route_anom"):
            if not len(p):
                return np.zeros(len(self.times))
            t_i, d = p.t_avail.to_numpy(), (1 - p.agree.to_numpy())
            q0 = self._running_rate(d, p.hops.to_numpy())
            if method == "qst_agg":
                return self._window_z(t_i, d, q0)
            if method == "parity_cusum_src":
                return self._cusum(t_i, d, p.src.to_numpy(), q0)
            return self._route_scores(t_i, d, q0)[0]
        raise ValueError(f"unknown method {method!r}")

    def _windows(self, t_item: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Index bounds [lo, hi) of the trailing window (t - W, t] of every decision time, for items sorted by
        availability time (``hi`` is also the number of items available at t)."""
        return (np.searchsorted(t_item, self.times - self.W, side="right"),
                np.searchsorted(t_item, self.times, side="right"))

    def _route_scores(self, t_i, d, q0):
        """Per-route window z-scores of parity disagreement; score = max over routes; node votes for localization."""
        code_of: dict = {}
        codes = np.array([code_of.setdefault(r, len(code_of)) for r in self.par.route.tolist()], dtype=np.int64)
        names = list(code_of)
        R = len(names)
        lo, hi = self._windows(t_i)
        d = np.asarray(d, dtype=float)
        series = np.zeros(len(self.times))
        votes = []
        for k in range(len(self.times)):
            zs = {}
            if hi[k] > lo[k]:
                sl = slice(lo[k], hi[k])
                c = codes[sl]
                n = np.bincount(c, minlength=R)
                sd = np.bincount(c, weights=d[sl], minlength=R)
                se = np.bincount(c, weights=q0[sl], minlength=R)
                sv = np.bincount(c, weights=q0[sl] * (1 - q0[sl]), minlength=R)
                for j in np.flatnonzero(n):
                    zs[names[j]] = (sd[j] - se[j]) / np.sqrt(max(sv[j], 1e-9))
            series[k] = max(zs.values()) if zs else 0.0
            votes.append(zs)
        return series, votes

    # -- localization ---------------------------------------------------------------------------
    def localize(self, method: str, t: int, threshold: float, margin: float = inf.CHI2_1_95) -> inf.Localization:
        """Suspect set at decision instant ``t`` (the last decision time <= t) on the trailing window."""
        k = int(np.searchsorted(self.times, t, side="right") - 1)
        if k < 0:
            return inf.Localization(None, (), (), False, 0.0, True, "no_evidence")
        if method in GLR_PARTS:
            return inf.localize(self.glr_state().glr[method][k], self.cands, threshold, margin)
        tk = int(self.times[k])
        return self.localize_interval(method, tk - self.W, tk, threshold, margin)

    def glr_vector(self, method: str, lo: int, t: int) -> np.ndarray:
        """Per-candidate GLR of ``method`` on the evidence available in (lo, t]."""
        parts = self.glr_interval(lo, t)
        g = np.zeros(len(self.cands.keys))
        for e in GLR_PARTS[method]:
            if e in parts:
                g = g + parts[e][0]
        return g

    def localize_interval(self, method: str, lo: int, t: int, threshold: float,
                          margin: float = inf.CHI2_1_95) -> inf.Localization:
        """Suspect set from the evidence available in (lo, t]: after an alarm at t_a the localizer accumulates
        evidence from ``lo = t_a - W`` (causal: ``lo`` and ``t`` are decision instants already passed)."""
        if t < lo or t <= 0:
            return inf.Localization(None, (), (), False, 0.0, True, "no_evidence")
        if method in GLR_PARTS:
            return inf.localize(self.glr_vector(method, lo, t), self.cands, threshold, margin)
        if method == "route_anom":
            p = self.par
            if not len(p):
                return inf.Localization(None, (), (), False, 0.0, True, "no_evidence")
            ta = p.t_avail.to_numpy()
            d = (1 - p.agree.to_numpy()).astype(float)
            q0 = self._running_rate(d, p.hops.to_numpy())
            w = (ta <= t) & (ta > lo)
            zs = {}
            if w.any():
                df = pd.DataFrame({"r": p.route.to_numpy()[w], "d": d[w], "e": q0[w]})
                for rt, g in df.groupby("r", sort=False):
                    e = g.e.to_numpy()
                    zs[rt] = (g.d.sum() - e.sum()) / np.sqrt(max((e * (1 - e)).sum(), 1e-9))
            pos = {rt: z for rt, z in zs.items() if z >= threshold}
            if not pos:
                return inf.Localization(None, (), (), False, max(zs.values(), default=0.0), True, "below_threshold")
            # intersection of anomalous routes: nodes interior to the most anomalous routes, ranked by vote share
            score: dict = {}
            for rt, z in pos.items():
                for v in rt[1:-1]:
                    score[v] = score.get(v, 0.0) + z
            if not score:
                return inf.Localization(None, (), (), False, max(pos.values()), True, "no_interior")
            ranked = sorted(score, key=lambda v: (-score[v], v))
            top = [v for v in ranked if np.isclose(score[v], score[ranked[0]])]
            sus = tuple(ranked[:3])
            if len(top) > 1:
                return inf.Localization(None, sus, sus, False, max(pos.values()), True, "tie")
            return inf.Localization(ranked[0], sus, sus, False, max(pos.values()), False, "ok")
        if method == "node_report_rate":
            r = self.rep[self.rep.t_avail <= t]
            r = r[r.t_avail > lo]
            if not len(r):
                return inf.Localization(None, (), (), False, 0.0, True, "no_evidence")
            g = r.groupby("node").y.agg(["sum", "count"])
            base = (r.y.sum() + 0.5) / (len(r) + 1)
            z = (g["sum"] - g["count"] * base) / np.sqrt(np.maximum(g["count"] * base * (1 - base), 1e-9))
            ranked = z.sort_values(ascending=False)
            if ranked.iloc[0] < threshold:
                return inf.Localization(None, (), (), False, float(ranked.iloc[0]), True, "below_threshold")
            ties = ranked[np.isclose(ranked, ranked.iloc[0])]
            sus = tuple(ranked.index[:3])
            if len(ties) > 1:
                return inf.Localization(None, sus, sus, False, float(ranked.iloc[0]), True, "tie")
            return inf.Localization(ranked.index[0], sus, sus, False, float(ranked.iloc[0]), False, "ok")
        raise ValueError(f"method {method!r} does not localize")

    def selectivity(self, method: str, t: int, node: str, lo: int | None = None) -> tuple[float, str | None]:
        """Attribution statistic at t for ``node``: GLR of the best selective (node, source) hypothesis minus the
        non-selective (node, *) GLR, and that source. Positive and >= chi2_1(0.95) => the effect is concentrated
        on one source (selective, consistent with a targeted attack); ~0 => non-selective (benign-like).
        Trailing window by default; evidence accumulated from ``lo`` when given."""
        k = int(np.searchsorted(self.times, t, side="right") - 1)
        if k < 0 or method not in GLR_PARTS:
            return 0.0, None
        g = self.glr_state().glr[method][k] if lo is None else self.glr_vector(method, lo, t)
        idx = self.cands.index()
        sel = [(g[j], key[2]) for key, j in idx.items() if key[0] == "sel" and key[1] == node]
        if not sel:
            return 0.0, None
        best, src = max(sel)
        j = idx.get(("node", node))
        return float(best - (g[j] if j is not None else 0.0)), src


# ---------------------------------------------------------------------------------------------
# Window features for learned detectors
# ---------------------------------------------------------------------------------------------
FEATURES = {
    "endpoint": ["n_issued", "n_out", "fail_frac", "fail_z", "max_src_fail_z", "n_src_fail", "reject_frac"],
    "ctrl_full": ["n_issued", "n_out", "fail_frac", "fail_z", "max_src_fail_z", "n_src_fail", "reject_frac",
                  "n_reports", "report_fail_frac", "max_node_fail_z", "max_node_src_fail_z"],
    "quantum": ["n_par", "disagree_frac", "disagree_z", "max_src_disagree_z", "dis_XX", "dis_YY", "dis_ZZ"],
}
FEATURES["joint"] = FEATURES["endpoint"] + FEATURES["quantum"]
FEATURES["joint_full"] = FEATURES["ctrl_full"] + FEATURES["quantum"]


def _z(k, n, p):
    return (k - n * p) / np.sqrt(max(n * p * (1 - p), 1e-9))


def _codes(values) -> tuple[np.ndarray, int]:
    """Integer codes of hashable values (missing values -> -1) and the number of distinct codes."""
    codes, uniq = pd.factorize(pd.Series(list(values), dtype=object), use_na_sentinel=True)
    return np.asarray(codes, dtype=np.int64), len(uniq)


def _group_max_z(codes: np.ndarray, K: int, y: np.ndarray, base: float) -> tuple[float, int]:
    """Max over the groups present (code >= 0) of the failure z-score against ``base``; groups with >= 1 failure."""
    ok = codes >= 0
    c, yy = codes[ok], y[ok]
    n = np.bincount(c, minlength=K)
    s = np.bincount(c, weights=yy, minlength=K)
    present = n > 0
    if not present.any():
        return 0.0, 0
    z = (s[present] - n[present] * base) / np.sqrt(np.maximum(n[present] * base * (1 - base), 1e-9))
    return float(z.max()), int((s[present] > 0).sum())


FEATURE_COLUMNS = ("n_issued", "reject_frac", "n_out", "fail_frac", "fail_z", "max_src_fail_z", "n_src_fail",
                   "n_reports", "report_fail_frac", "max_node_fail_z", "max_node_src_fail_z", "n_par",
                   "disagree_frac", "disagree_z", "max_src_disagree_z", "dis_XX", "dis_YY", "dis_ZZ")
COUNT_FEATURES = ("n_issued", "n_out", "n_src_fail", "n_reports", "n_par")


def window_features(eng: ScenarioEngine) -> pd.DataFrame:
    """One row per decision instant with every feature of every view (each view later selects its columns).

    Vectorised: every evidence table is sorted by availability time, so the trailing window (t - W, t] is a
    contiguous slice and the history available at t is a prefix. :func:`window_features_reference` is the direct
    pandas computation; ``tests/test_bench_inference.py`` checks that both agree."""
    rq, o, r, p = eng.obs.requests, eng.out, eng.rep, eng.par
    T = len(eng.times)
    F = {c: np.zeros(T) for c in FEATURE_COLUMNS}
    # requests: issued in the window; outcomes known in the window (share REJECTED)
    lo, hi = eng._windows(np.sort(rq.t_issue_avail.to_numpy(np.int64)))
    F["n_issued"] = (hi - lo).astype(float)
    t_out = rq.t_out.to_numpy(float)
    known = ~np.isnan(t_out)
    order = np.argsort(t_out[known], kind="stable")
    t_done = t_out[known][order]
    rej = (rq.outcome.to_numpy(object)[known][order] == "REJECTED").astype(float)
    crej = np.concatenate([[0.0], np.cumsum(rej)])
    lo_d = np.searchsorted(t_done, eng.times - eng.W, side="right")
    hi_d = np.searchsorted(t_done, eng.times, side="right")
    nd = hi_d - lo_d
    F["reject_frac"] = np.where(nd > 0, (crej[hi_d] - crej[lo_d]) / np.maximum(nd, 1), 0.0)
    # outcomes: failure per source
    y_o = o.y.to_numpy(float)
    src_o, K_o = _codes(o.src)
    lo_o, hi_o = eng._windows(o.t_avail.to_numpy(np.int64))
    cy = np.concatenate([[0.0], np.cumsum(y_o)])
    # reports: failure per node and per node x source (a report without a known source joins no node x source group)
    y_r = r.y.to_numpy(float)
    node_r, K_n = _codes(r.node)
    if len(r):
        ns_r, K_ns = _codes(zip(r.node, r.src))
        ns_r = np.where(r.src.isna().to_numpy(), -1, ns_r)
    else:
        ns_r, K_ns = np.zeros(0, np.int64), 0
    lo_r, hi_r = eng._windows(r.t_avail.to_numpy(np.int64))
    cyr = np.concatenate([[0.0], np.cumsum(y_r)])
    # parities: disagreement per source and per basis
    d_p = (1 - p.agree.to_numpy(np.int64)).astype(float) if len(p) else np.zeros(0)
    src_p, K_p = _codes(p.src)
    basis = p.basis.to_numpy(object) if len(p) else np.zeros(0, object)
    lo_p, hi_p = eng._windows(p.t_avail.to_numpy(np.int64))
    cdp = np.concatenate([[0.0], np.cumsum(d_p)])
    for k in range(T):
        a, b = lo_o[k], hi_o[k]
        base_o = (cy[b] + 0.5) / (b + 1)
        n = b - a
        F["n_out"][k] = n
        if n:
            s = cy[b] - cy[a]
            F["fail_frac"][k] = s / n
            F["fail_z"][k] = _z(s, n, base_o)
            F["max_src_fail_z"][k], F["n_src_fail"][k] = _group_max_z(src_o[a:b], K_o, y_o[a:b], base_o)
        a, b = lo_r[k], hi_r[k]
        base_r = (cyr[b] + 0.5) / (b + 1)
        n = b - a
        F["n_reports"][k] = n
        if n:
            F["report_fail_frac"][k] = (cyr[b] - cyr[a]) / n
            F["max_node_fail_z"][k] = _group_max_z(node_r[a:b], K_n, y_r[a:b], base_r)[0]
            F["max_node_src_fail_z"][k] = _group_max_z(ns_r[a:b], K_ns, y_r[a:b], base_r)[0]
        a, b = lo_p[k], hi_p[k]
        base_p = (cdp[b] + 0.5) / (b + 1)
        n = b - a
        F["n_par"][k] = n
        if n:
            s = cdp[b] - cdp[a]
            F["disagree_frac"][k] = s / n
            F["disagree_z"][k] = _z(s, n, base_p)
            F["max_src_disagree_z"][k] = _group_max_z(src_p[a:b], K_p, d_p[a:b], base_p)[0]
            for bs in ("XX", "YY", "ZZ"):
                m = basis[a:b] == bs
                F[f"dis_{bs}"][k] = float(d_p[a:b][m].mean()) if m.any() else 0.0
    out = pd.DataFrame({"t": eng.times.astype(np.int64), **F})
    for c in COUNT_FEATURES:
        out[c] = out[c].astype(np.int64)
    return out


def window_features_reference(eng: ScenarioEngine) -> pd.DataFrame:
    """Direct (slow) pandas computation of :func:`window_features`; kept as the test oracle."""
    rq, o, r, p = eng.obs.requests, eng.out, eng.rep, eng.par
    rows = []
    for t in eng.times:
        lo = t - eng.W
        f = {"t": int(t)}
        iss = rq[(rq.t_issue_avail <= t) & (rq.t_issue_avail > lo)]
        f["n_issued"] = len(iss)
        done = rq[(rq.t_out <= t) & (rq.t_out > lo)]
        f["reject_frac"] = float((done.outcome == "REJECTED").mean()) if len(done) else 0.0
        hist_o = o[o.t_avail <= t]
        base_o = (hist_o.y.sum() + 0.5) / (len(hist_o) + 1)
        w = hist_o[hist_o.t_avail > lo]
        f["n_out"] = len(w)
        f["fail_frac"] = float(w.y.mean()) if len(w) else 0.0
        f["fail_z"] = _z(w.y.sum(), len(w), base_o) if len(w) else 0.0
        if len(w):
            gs = w.groupby("src").y.agg(["sum", "count"])
            zs = [(_z(s_, c_, base_o)) for s_, c_ in zip(gs["sum"], gs["count"])]
            f["max_src_fail_z"] = float(max(zs))
            f["n_src_fail"] = int((gs["sum"] > 0).sum())
        else:
            f["max_src_fail_z"] = 0.0
            f["n_src_fail"] = 0
        hist_r = r[r.t_avail <= t]
        base_r = (hist_r.y.sum() + 0.5) / (len(hist_r) + 1)
        wr = hist_r[hist_r.t_avail > lo]
        f["n_reports"] = len(wr)
        f["report_fail_frac"] = float(wr.y.mean()) if len(wr) else 0.0
        if len(wr):
            gn = wr.groupby("node").y.agg(["sum", "count"])
            f["max_node_fail_z"] = float(max(_z(s_, c_, base_r) for s_, c_ in zip(gn["sum"], gn["count"])))
            gns = wr.groupby(["node", "src"]).y.agg(["sum", "count"])
            f["max_node_src_fail_z"] = float(max(_z(s_, c_, base_r) for s_, c_ in zip(gns["sum"], gns["count"])))
        else:
            f["max_node_fail_z"] = f["max_node_src_fail_z"] = 0.0
        hist_p = p[p.t_avail <= t]
        d_hist = 1 - hist_p.agree
        base_p = (d_hist.sum() + 0.5) / (len(hist_p) + 1)
        wp = hist_p[hist_p.t_avail > lo]
        dw = 1 - wp.agree
        f["n_par"] = len(wp)
        f["disagree_frac"] = float(dw.mean()) if len(wp) else 0.0
        f["disagree_z"] = _z(dw.sum(), len(wp), base_p) if len(wp) else 0.0
        if len(wp):
            gp = wp.assign(d=dw).groupby("src").d.agg(["sum", "count"])
            f["max_src_disagree_z"] = float(max(_z(s_, c_, base_p) for s_, c_ in zip(gp["sum"], gp["count"])))
        else:
            f["max_src_disagree_z"] = 0.0
        for b in ("XX", "YY", "ZZ"):
            wb = wp[wp.basis == b]
            f[f"dis_{b}"] = float((1 - wb.agree).mean()) if len(wb) else 0.0
        rows.append(f)
    return pd.DataFrame(rows)
