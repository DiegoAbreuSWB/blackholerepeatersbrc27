"""Evidence store and per-stream GLR scans of the controller (online decisions and offline replay share this code).

The controller turns the telemetry it has *received* into three evidence streams (docs/sbrc/01_architecture.md):

* ``outcome`` -- one item per finished request with >= 2 hops (outcome SUCCESS, FAIL_SWAP or TIMEOUT; REJECTED is
  excluded), y = 1 for a failure. Path: the RSVP-confirmed path when it has arrived, else the requested route.
  Available when the OUTCOME message arrives. Endpoint-authored.
* ``report`` -- one item per SWAP_REPORT, y = 1 for a reported failure, attributed to (node, source of the
  request). Authored by the repeater itself: a compromised repeater may lie or stay silent. A report whose
  request is not yet known (REQ_ISSUED not arrived) becomes usable when the REQ_ISSUED arrives.
* ``parity`` -- one item per verification pair once *both* MEAS_RESULT messages have arrived (availability = the
  later arrival): basis and whether the parity agrees with |Phi+>.

Candidates are fixed by the topology (never by outcomes): selective (node v, source s), non-selective (node v)
and link {u, w} hypotheses (:mod:`qra.benchmark.inference`). The GLR of a stream on the interval (lo, t) uses only
items with ``lo < t_avail < t`` (strictly before the decision instant, so the order of same-instant events never
matters) and a causal reference: the items available at ``lo`` when there are >= 30 of them, else all items
available before t (the benchmark's rule). Items are appended in arrival order, so availability times are
non-decreasing and windows are contiguous slices.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from ..benchmark import inference as inf

STREAMS = ("outcome", "report", "parity")
FAIL = ("FAIL_SWAP", "TIMEOUT")
MIN_REFERENCE = 30
VERIFY_SIGN = {"XX": 1, "YY": -1, "ZZ": 1}


def topology_candidates(graph) -> inf.Candidates:
    """Every node as selective (v, s) and non-selective hypothesis, every link as non-selective hypothesis."""
    nodes = sorted(graph.nodes)
    keys = [("sel", v, s) for v in nodes for s in nodes if s != v]
    keys += [("node", v) for v in nodes]
    keys += [("link",) + tuple(sorted(e)) for e in sorted(tuple(sorted(e)) for e in graph.edges)]
    return inf.Candidates(keys, [k[1] if k[0] != "link" else None for k in keys], np.array([k[0] for k in keys]))


@dataclass
class _Stream:
    t: list = field(default_factory=list)          # availability instants (non-decreasing)
    y: list = field(default_factory=list)          # failure flag (outcome, report) | agree (parity)
    hops: list = field(default_factory=list)
    basis: list = field(default_factory=list)
    src: list = field(default_factory=list)
    route: list = field(default_factory=list)      # tuple path (outcome, parity) | (node,) (report)
    rid: list = field(default_factory=list)
    memb: list = field(default_factory=list)       # candidate membership rows (float32)
    _cache: dict | None = None

    def append(self, **kw) -> None:
        for k, v in kw.items():
            getattr(self, k).append(v)
        self._cache = None

    def arrays(self) -> dict:
        if self._cache is None:
            n = len(self.t)
            self._cache = {
                "t": np.asarray(self.t, dtype=np.int64), "y": np.asarray(self.y, dtype=np.int64),
                "hops": np.asarray(self.hops, dtype=np.int64), "basis": np.asarray(self.basis, dtype=object),
                "memb": np.vstack(self.memb) if n else None,
            }
        return self._cache

    def __len__(self) -> int:
        return len(self.t)


class EvidenceStore:
    """What the controller knows, built only from received messages (:meth:`ingest`)."""

    def __init__(self, graph):
        self.graph = graph
        self.cands = topology_candidates(graph)
        self.idx = self.cands.index()
        self.C = len(self.cands.keys)
        self.requests: dict = {}          # rid -> dict(src, dst, requested, confirmed, version, t_avail)
        self.streams = {s: _Stream() for s in STREAMS}
        self._pending_reports: dict = {}  # rid -> [(node, y)]
        self._meas: dict = {}             # rid -> {measurer: (basis, bit, t)}
        self._seen: set = set()           # msg ids (duplicates are ignored)
        self.n_duplicates = 0

    # -- membership ----------------------------------------------------------------------------
    def _route_row(self, src, path) -> np.ndarray:
        row = np.zeros(self.C, dtype=np.float32)
        for v in path[1:-1]:
            for k in (("sel", v, src), ("node", v)):
                j = self.idx.get(k)
                if j is not None:
                    row[j] = 1
        for e in zip(path, path[1:]):
            j = self.idx.get(("link",) + tuple(sorted(e)))
            if j is not None:
                row[j] = 1
        return row

    def _report_row(self, node, src) -> np.ndarray:
        row = np.zeros(self.C, dtype=np.float32)
        for k in (("sel", node, src), ("node", node)):
            j = self.idx.get(k)
            if j is not None:
                row[j] = 1
        return row

    def path_of(self, rid):
        rq = self.requests.get(rid)
        if rq is None:
            return None
        return rq.get("confirmed") or rq.get("requested")

    # -- ingestion ---------------------------------------------------------------------------------
    def ingest(self, kind: str, p: dict, t_arrival: int, msg_id=None) -> None:
        """Add one received message (payload ``p``) available at ``t_arrival``."""
        if msg_id is not None:
            if msg_id in self._seen:
                self.n_duplicates += 1
                return
            self._seen.add(msg_id)
        t = int(t_arrival)
        rid = p.get("rid")
        if kind == "REQ_ISSUED":
            self.requests[rid] = dict(src=p["src"], dst=p["dst"], requested=tuple(p["requested_route"]),
                                      confirmed=None, version=p.get("route_version", 0), t_avail=t)
            for node, y in self._pending_reports.pop(rid, []):
                self._add_report(rid, node, y, t)
        elif kind == "PATH_CONFIRMED":
            rq = self.requests.setdefault(rid, dict(src=None, dst=None, requested=None, confirmed=None, version=None,
                                                    t_avail=None))
            if p.get("approved") and p.get("confirmed_path"):
                rq["confirmed"] = tuple(p["confirmed_path"])
        elif kind == "OUTCOME":
            out = p["outcome"]
            rq = self.requests.get(rid)
            path = self.path_of(rid)
            if rq is None or rq.get("src") is None or path is None or out not in ("SUCCESS",) + FAIL:
                return
            if len(path) - 1 < 2:
                return
            self.streams["outcome"].append(t=t, y=int(out in FAIL), hops=len(path) - 1, basis="", src=rq["src"],
                                           route=path, rid=rid, memb=self._route_row(rq["src"], path))
        elif kind == "SWAP_REPORT":
            y = int(not p["success"])
            if rid in self.requests and self.requests[rid].get("src") is not None:
                self._add_report(rid, p["node"], y, t)
            else:
                self._pending_reports.setdefault(rid, []).append((p["node"], y))
        elif kind == "MEAS_RESULT":
            m = self._meas.setdefault(rid, {})
            m[p["measurer"]] = (p["basis"], int(p["bit"]), t)
            rq = self.requests.get(rid)
            if len(m) == 2 and rq is not None and rq.get("src") is not None:
                (b1, m1, t1), (b2, m2, t2) = m[rq["src"]], m[rq["dst"]]
                path = self.path_of(rid)
                if b1 != b2 or path is None:
                    return
                par = -1 if (m1 ^ m2) else 1
                self.streams["parity"].append(t=max(t1, t2), y=int(par == VERIFY_SIGN[b1]), hops=len(path) - 1,
                                              basis=b1, src=rq["src"], route=path, rid=rid,
                                              memb=self._route_row(rq["src"], path))
        elif kind in ("ROUTE_RULE", "ROUTE_DIAG", "RULE_ACK"):
            return
        else:
            raise ValueError(kind)

    def _add_report(self, rid, node, y, t) -> None:
        src = self.requests[rid]["src"]
        self.streams["report"].append(t=t, y=y, hops=0, basis="", src=src, route=(node,), rid=rid,
                                      memb=self._report_row(node, src))

    # -- GLR scans ---------------------------------------------------------------------------------
    def glr(self, stream: str, lo: int, t: int, ref_from: int | None = None):
        """(glr per candidate, theta per candidate, n items) of ``stream`` on items with lo < t_avail < t.

        ``ref_from`` (a routing change, e.g. the last rule the controller issued): only items available after it are
        used, both in the window and in the reference, so evidence from before a change of the traffic pattern is not
        compared with evidence after it; until >= 30 such items precede the window the stream gives no evidence
        (settling), instead of comparing the window with itself."""
        st = self.streams[stream]
        zero = np.zeros(self.C)
        if not len(st):
            return zero, (np.ones(self.C) if stream == "parity" else zero.copy()), 0
        A = st.arrays()
        ta = A["t"]
        r0 = int(np.searchsorted(ta, ref_from, side="right")) if ref_from is not None else 0
        a = max(int(np.searchsorted(ta, lo, side="right")), r0)
        b = int(np.searchsorted(ta, t, side="left"))
        if b <= a:
            return zero, (np.ones(self.C) if stream == "parity" else zero.copy()), 0
        n_pre = max(int(np.searchsorted(ta, lo, side="right")) - r0, 0)
        if ref_from is not None and n_pre < MIN_REFERENCE:
            # settling after a routing change: no statistic until the new reference holds >= 30 items
            return zero, (np.ones(self.C) if stream == "parity" else zero.copy()), 0
        ref = slice(r0, r0 + n_pre) if n_pre >= MIN_REFERENCE else slice(r0, b)
        win = slice(a, b)
        memb = A["memb"][win]
        if stream == "parity":
            lam0 = inf.parity_baseline(A["hops"][ref], A["basis"][ref], A["y"][ref], A["hops"][win], A["basis"][win])
            sig = np.where(A["y"][win] == 1, 1.0, -1.0) * lam0
            g, th = inf.glr_parity(sig, memb)
        elif stream == "outcome":
            p0 = inf.rate_baseline(A["hops"][ref], A["y"][ref], A["hops"][win])
            g, th = inf.glr_failure(A["y"][win].astype(float), p0, memb)
        else:
            nref = ref.stop - ref.start
            p0 = inf.rate_baseline(np.zeros(nref), A["y"][ref], np.zeros(b - a))
            g, th = inf.glr_failure(A["y"][win].astype(float), p0, memb)
        return g, th, b - a

    def stat(self, stream: str, t: int, window_ps: int, ref_from: int | None = None) -> float:
        g, _, _ = self.glr(stream, t - window_ps, t, ref_from)
        return float(g.max()) if len(g) else 0.0

    def localize(self, stream: str, lo: int, t: int, threshold: float, margin: float = inf.CHI2_1_95,
                 max_set: int = 3, ref_from: int | None = None) -> tuple[inf.Localization, np.ndarray]:
        g, _, _ = self.glr(stream, lo, t, ref_from)
        return inf.localize(g, self.cands, threshold, margin, max_set), g

    def selectivity(self, g: np.ndarray, node) -> tuple[float, object]:
        """Best selective (node, s) GLR minus the non-selective (node, *) GLR, and that source."""
        best, src = -np.inf, None
        for s in sorted(self.graph.nodes):
            j = self.idx.get(("sel", node, s))
            if j is not None and g[j] > best:
                best, src = float(g[j]), s
        if src is None:
            return 0.0, None
        j = self.idx.get(("node", node))
        return best - (float(g[j]) if j is not None else 0.0), src

    def counts(self, t: int) -> dict:
        """Number of items of each stream available before t (decision log)."""
        out = {}
        for s, st in self.streams.items():
            out[s] = int(np.searchsorted(st.arrays()["t"], t, side="left")) if len(st) else 0
        return out


def replay(graph, received: list[dict]) -> EvidenceStore:
    """Rebuild a controller's evidence store offline from its received-message records (``kind``, ``payload``,
    ``t_arrival``, ``msg_id``), fed in arrival order: the offline store equals the online one."""
    store = EvidenceStore(graph)
    for m in sorted(received, key=lambda r: (r["t_arrival"], r["seq"])):
        store.ingest(m["kind"], m["payload"], m["t_arrival"], m.get("msg_id"))
    return store
