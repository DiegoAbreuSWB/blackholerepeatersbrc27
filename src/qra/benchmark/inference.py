"""Inverse inference: generalized-likelihood-ratio (GLR) scan over component hypotheses (QNT localization).

Hypotheses (candidates), all multiplicative on the forward model of :mod:`qra.benchmark.forward`:

* ``("sel", v, s)``  selective: only requests from source ``s`` whose route has ``v`` as interior node are affected;
* ``("node", v)``    non-selective node fault: every request with ``v`` interior;
* ``("link", u, w)`` non-selective link fault: every request whose route uses link {u, w} (integrity and
  availability evidence only; self-reports are per node);
* the null hypothesis: no component affected.

Evidence types: ``parity`` (one measured pair: agree with the |Phi+> sign or not), ``outcome`` (one finished request
with >= 2 hops: failed or not), ``report`` (one node self-report of a swap). For each type the baseline (lambda0 or
p0) is estimated from all the evidence available so far (causal), smoothed; a candidate's GLR is
2 max_theta [LL(theta) - LL(null)] with theta = kappa in [0, 1] (parities, effect kappa * lambda0) or delta in [0, 1]
(failures, effect p0 + (1 - p0) delta), profiled on a fixed grid.

Identifiability: two candidates with the same member set on the available evidence have *identical* GLRs (the
likelihood depends on the data only through the members); this is exact, not a power limitation, and
:func:`equivalence_classes` returns such classes. :func:`incidence_rank` gives the rank of the route-component
incidence matrix of a set of routes.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

GRID = np.linspace(0.0, 1.0, 51)
CHI2_1_95 = 3.841458820694124


@dataclass
class Candidates:
    keys: list            # candidate tuples
    nodes: list           # node uid of each candidate (None for links)
    kind: np.ndarray      # "sel" | "node" | "link"

    def index(self) -> dict:
        return {k: i for i, k in enumerate(self.keys)}


def build_candidates(routes, sources, nodes=None, links: bool = True) -> Candidates:
    """Candidates over the components that appear as interior nodes / links of ``routes`` (tuples of uids) and the
    ``sources``. Built from the topology and the planned routes only (no outcomes)."""
    inner, link_set = set(), set()
    for r in routes:
        inner.update(r[1:-1])
        link_set.update(tuple(sorted(e)) for e in zip(r, r[1:]))
    nodes = sorted(inner if nodes is None else nodes)
    keys = [("sel", v, s) for v in nodes for s in sorted(set(sources)) if s != v]
    keys += [("node", v) for v in nodes]
    if links:
        keys += [("link",) + e for e in sorted(link_set)]
    return Candidates(keys, [k[1] if k[0] != "link" else None for k in keys], np.array([k[0] for k in keys]))


def membership(items: pd.DataFrame, cands: Candidates, evidence: str) -> np.ndarray:
    """Boolean (n_items x n_candidates) matrix: item i is affected under candidate j. ``items`` needs ``src``,
    ``route`` and ``interior`` (parities, outcomes) or ``node`` and ``src`` (reports)."""
    idx = cands.index()
    m = np.zeros((len(items), len(cands.keys)), dtype=np.float32)
    if evidence == "report":
        for i, (v, s) in enumerate(zip(items["node"], items["src"])):
            for k in (("sel", v, s), ("node", v)):
                j = idx.get(k)
                if j is not None:
                    m[i, j] = 1
        return m
    for i, (s, route, inner) in enumerate(zip(items["src"], items["route"], items["interior"])):
        for v in inner:
            for k in (("sel", v, s), ("node", v)):
                j = idx.get(k)
                if j is not None:
                    m[i, j] = 1
        for e in zip(route, route[1:]):
            j = idx.get(("link",) + tuple(sorted(e)))
            if j is not None:
                m[i, j] = 1
    return m


# ---------------------------------------------------------------------------------------------
# Baselines (causal, smoothed)
# ---------------------------------------------------------------------------------------------
SHRINK = 5.0     # pseudo-observations pulling a group's rate towards the pooled rate


def parity_baseline(hops: np.ndarray, basis: np.ndarray, agree: np.ndarray, hops_q: np.ndarray,
                    basis_q: np.ndarray) -> np.ndarray:
    """lambda0 = 1 - 2 q per queried (hops, basis), q the disagreement rate of the reference pairs of that group,
    shrunk towards the pooled rate q_all = (M + 1/2) / (N + 1) with ``SHRINK`` pseudo-observations:
    q = (m + SHRINK q_all) / (n + SHRINK). Clipped to [0.02, 0.999]."""
    n_all = len(hops)
    q_all = ((n_all - agree.sum()) + 0.5) / (n_all + 1.0) if n_all else 0.05
    out = np.empty(len(hops_q))
    cache = {}
    for i, (h, b) in enumerate(zip(hops_q, basis_q)):
        key = (int(h), b)
        if key not in cache:
            mk = (hops == h) & (basis == b)
            n = int(mk.sum())
            m = n - int(agree[mk].sum())
            cache[key] = 1.0 - 2.0 * (m + SHRINK * q_all) / (n + SHRINK)
        out[i] = cache[key]
    return np.clip(out, 0.02, 0.999)


def rate_baseline(group: np.ndarray, y: np.ndarray, group_q: np.ndarray) -> np.ndarray:
    """Failure probability per queried group (hop count for outcomes; a constant for reports): the group's rate
    shrunk towards the pooled Jeffreys rate with ``SHRINK`` pseudo-observations; clipped to [0.001, 0.98]."""
    out = np.empty(len(group_q))
    pooled = (y.sum() + 0.5) / (len(y) + 1.0) if len(y) else 0.1
    cache = {}
    for i, g in enumerate(group_q):
        if g not in cache:
            mk = group == g
            cache[g] = (y[mk].sum() + SHRINK * pooled) / (mk.sum() + SHRINK)
        out[i] = cache[g]
    return np.clip(out, 0.001, 0.98)


# ---------------------------------------------------------------------------------------------
# GLR on a fixed grid
# ---------------------------------------------------------------------------------------------
def glr_parity(a: np.ndarray, memb: np.ndarray, grid: np.ndarray = GRID):
    """a_i = sigma_i * lambda0_i (sigma = +1 agree, -1 disagree). Returns (glr, kappa_hat) per candidate:
    LL(kappa) - LL(1) summed over members, kappa in ``grid``."""
    if len(a) == 0:
        z = np.zeros(memb.shape[1])
        return z, np.ones(memb.shape[1])
    ll = np.log1p(grid[:, None] * a[None, :])                 # (G, n)
    ll1 = np.log1p(a)                                         # kappa = 1 (null)
    tot = (ll - ll1[None, :]) @ memb                          # (G, C)
    j = np.argmax(tot, axis=0)
    best = tot[j, np.arange(tot.shape[1])]
    return 2.0 * np.maximum(best, 0.0), grid[j]


def glr_failure(y: np.ndarray, p0: np.ndarray, memb: np.ndarray, grid: np.ndarray = GRID):
    """Bernoulli failures with p = p0 + (1 - p0) delta on members; returns (glr, delta_hat) per candidate."""
    if len(y) == 0:
        z = np.zeros(memb.shape[1])
        return z, np.zeros(memb.shape[1])
    p = p0[None, :] + (1.0 - p0[None, :]) * grid[:, None]
    p = np.clip(p, 1e-9, 1 - 1e-9)
    ll = y[None, :] * np.log(p) + (1 - y[None, :]) * np.log1p(-p)
    ll0 = y * np.log(p0) + (1 - y) * np.log1p(-p0)
    tot = (ll - ll0[None, :]) @ memb
    j = np.argmax(tot, axis=0)
    best = tot[j, np.arange(tot.shape[1])]
    return 2.0 * np.maximum(best, 0.0), grid[j]


# ---------------------------------------------------------------------------------------------
# Suspect sets and identifiability
# ---------------------------------------------------------------------------------------------
@dataclass
class Localization:
    top_node: str | None          # best node (None when abstaining)
    suspects: tuple               # nodes whose best hypothesis is within the LR margin of the maximum
    components: tuple             # every candidate key within the margin (nodes and links)
    selective: bool               # best explanation is a selective (node, source) hypothesis
    max_glr: float
    abstain: bool
    reason: str


def localize(glr: np.ndarray, cands: Candidates, threshold: float, margin: float = CHI2_1_95,
             max_set: int = 3) -> Localization:
    """Suspect set: candidates with GLR >= max - ``margin`` (likelihood-ratio confidence set). Abstain when the
    maximum is below ``threshold`` (no evidence), or the node set is empty (only links) or larger than ``max_set``.
    ``top_node`` is the best node; ties (identical GLRs, e.g. equivalent candidates) make every tied node a suspect
    and force abstention from a single answer when more than one node ties at the top."""
    if len(glr) == 0 or not np.isfinite(glr).any():
        return Localization(None, (), (), False, 0.0, True, "no_evidence")
    gmax = float(np.max(glr))
    if gmax < threshold:
        return Localization(None, (), (), False, gmax, True, "below_threshold")
    near = np.where(glr >= gmax - margin)[0]
    comps = tuple(cands.keys[i] for i in near)
    node_score = {}
    for i in near:
        v = cands.nodes[i]
        if v is not None:
            node_score[v] = max(node_score.get(v, -np.inf), glr[i])
    suspects = tuple(sorted(node_score, key=lambda v: (-node_score[v], v)))
    jbest = int(np.argmax(glr))
    selective = cands.kind[jbest] == "sel"
    if not suspects:
        return Localization(None, (), comps, selective, gmax, True, "link_only")
    top_ties = [v for v in suspects if np.isclose(node_score[v], node_score[suspects[0]], rtol=0, atol=1e-9)]
    if len(suspects) > max_set:
        return Localization(None, suspects, comps, selective, gmax, True, "set_too_large")
    if len(top_ties) > 1:
        return Localization(None, suspects, comps, selective, gmax, True, "tie")
    return Localization(suspects[0], suspects, comps, selective, gmax, False, "ok")


def equivalence_classes(memb: np.ndarray, cands: Candidates) -> list[list]:
    """Candidates with identical member columns (identical likelihood under any data on these items)."""
    groups: dict = {}
    for j, k in enumerate(cands.keys):
        col = memb[:, j]
        if col.sum() == 0:
            continue
        groups.setdefault(col.tobytes(), []).append(k)
    return [g for g in groups.values() if len(g) > 1]


def incidence_rank(routes, components) -> int:
    """Rank of the 0/1 matrix routes x components (component in route's interior nodes or links)."""
    if not routes or not components:
        return 0
    m = np.zeros((len(routes), len(components)))
    for i, r in enumerate(routes):
        inner = set(r[1:-1])
        edges = {tuple(sorted(e)) for e in zip(r, r[1:])}
        for j, c in enumerate(components):
            m[i, j] = c in inner or (isinstance(c, tuple) and tuple(sorted(c)) in edges)
    return int(np.linalg.matrix_rank(m))
