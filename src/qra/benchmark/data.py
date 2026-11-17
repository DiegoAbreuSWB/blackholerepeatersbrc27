"""Observable streams and evaluation truth of one benchmark scenario (docs/benchmark/00_protocol.md §2-3).

:func:`load_observations` reads only the exported views (G1 controller, G3 measurement) of one observation level
and returns an :class:`Observations` object: the only input a detector or localizer ever receives. Ground truth
(G0 episode, scenario factors) is read by :func:`load_truth` into a separate :class:`Truth` object that only the
evaluation code uses. Every observable row carries ``t_avail`` (ps): the instant it reaches the controller;
detectors must use a row only once ``t_avail <= t_decision`` (:meth:`Observations.until`).

Units: times in ps (``PS`` per second); identities are the per-scenario exported uids (``u07``).
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from pathlib import Path

import numpy as np
import pandas as pd

PS = 10**12
# expected sign of each correlator on |Phi+>: <XX> = +1, <YY> = -1, <ZZ> = +1
BASIS_SIGN = {"XX": 1, "YY": -1, "ZZ": 1}
FAIL_OUTCOMES = ("FAIL_SWAP", "TIMEOUT")
VIEWS = ("ctrl_full", "endpoint", "quantum", "joint", "joint_full")
VIEW_PARTS = {"ctrl_full": ("requests", "reports"), "endpoint": ("requests",), "quantum": ("parities",),
              "joint": ("requests", "parities"), "joint_full": ("requests", "reports", "parities")}


def obs_id(delay_ps: int, loss: float, budget: float) -> str:
    """Observation-level tag of ``exporter.observation_levels`` (``d10000000000_l0_b0.05``)."""
    def num(x):
        x = float(x)
        return str(int(x)) if x.is_integer() else repr(x)
    return f"d{int(delay_ps)}_l{num(loss)}_b{num(budget)}"


def _table(root: Path, view: str, table: str, sid: str) -> pd.DataFrame:
    p = Path(root) / f"view={view}" / f"table={table}" / f"scenario={sid}"
    return pd.read_parquet(p)


@dataclass
class Observations:
    """What an observer of a given view may use. ``requests``: one row per issued request (route known at issue);
    ``outcome`` / ``t_out`` are filled only when the outcome row is available. ``reports``: node self-reports of
    swaps (``ctrl_full`` only). ``parities``: one +-1 parity per measured pair with its basis (``quantum``)."""
    scenario_id: str
    view: str
    requests: pd.DataFrame
    reports: pd.DataFrame
    parities: pd.DataFrame
    t_end: int
    meta: dict = field(default_factory=dict)

    def until(self, t: int) -> "Observations":
        """The observations available at decision instant ``t`` (rows with ``t_avail <= t``; an outcome whose row
        is not yet available is hidden)."""
        rq = self.requests[self.requests.t_issue_avail <= t].copy()
        late = rq.t_out > t
        rq.loc[late, "outcome"] = None
        rq.loc[late, "t_out"] = np.nan
        return replace(self, requests=rq, reports=self.reports[self.reports.t_avail <= t],
                       parities=self.parities[self.parities.t_avail <= t])

    def restricted(self, view: str) -> "Observations":
        """The same scenario seen through a narrower view (drops the parts the view does not contain)."""
        parts = VIEW_PARTS[view]
        empty = lambda df: df.iloc[0:0]   # noqa: E731
        return replace(self, view=view,
                       requests=self.requests if "requests" in parts else empty(self.requests),
                       reports=self.reports if "reports" in parts else empty(self.reports),
                       parities=self.parities if "parities" in parts else empty(self.parities))


@dataclass
class Truth:
    """Evaluation-only ground truth of one scenario (G0)."""
    scenario_id: str
    kind: str                     # none | attack | benign
    condition: str
    node_uid: str | None
    target_uid: str | None
    t_on: int
    t_off: int
    t_first_opportunity: float
    t_first_action: float
    n_actions: int
    factors: dict


def load_observations(root, sid: str, obs: str, view: str = "joint_full") -> Observations:
    """Observable streams of one scenario at observation level ``obs`` (``obs_id``), seen through ``view``."""
    g1 = _table(root, "G1", f"g1_controller__{obs}", sid)
    g3 = _table(root, "G3", f"g3_measurement__{obs}", sid)
    iss = g1[g1.kind == "REQUEST_ISSUED"]
    routes = iss.route_uids.fillna("")
    req = pd.DataFrame({
        "request_id": iss.request_id.astype("int64").to_numpy(),
        "src": iss.src_uid.astype(str).to_numpy(), "dst": iss.dst_uid.astype(str).to_numpy(),
        "route": [tuple(r.split("-")) if r else () for r in routes],
        "t_issue": iss.t_event_ps.astype("int64").to_numpy(),
        "t_issue_avail": iss.t_available_ps.astype("int64").to_numpy(),
    })
    req["interior"] = [r[1:-1] for r in req.route]
    req["hops"] = [max(len(r) - 1, 0) for r in req.route]
    out = g1[g1.kind == "OUTCOME_KNOWN"][["request_id", "outcome", "t_available_ps", "consumed_by_measurement"]]
    out = out.rename(columns={"t_available_ps": "t_out", "consumed_by_measurement": "measured"})
    out["request_id"] = out.request_id.astype("int64")
    req = req.merge(out, on="request_id", how="left")
    req["t_out"] = req.t_out.astype("float64")
    req = req.sort_values("t_issue_avail", kind="stable").reset_index(drop=True)
    sw = g1[g1.kind == "SWAP"]
    rep = pd.DataFrame({"request_id": sw.request_id.astype("int64").to_numpy(),
                        "node": sw.node_uid.astype(str).to_numpy(),
                        "ok": sw.reported_success.astype(bool).to_numpy(),
                        "t_avail": sw.t_available_ps.astype("int64").to_numpy()})
    rep = rep.merge(req[["request_id", "src"]], on="request_id", how="left").sort_values("t_avail", kind="stable")
    par = pd.DataFrame({"request_id": g3.request_id.astype("int64").to_numpy(), "basis": g3.basis.astype(str).to_numpy(),
                        "parity": g3.outcome_parity.astype("int64").to_numpy(),
                        "t_avail": g3.t_available_ps.astype("int64").to_numpy(),
                        "t_measured": g3.t_measured_ps.astype("int64").to_numpy()})
    par["sign"] = par.basis.map(BASIS_SIGN).astype("int64")
    par["agree"] = (par.parity == par.sign).astype("int64")       # 1: the parity expected for |Phi+>
    par = par.merge(req[["request_id", "src", "dst", "route", "interior", "hops"]], on="request_id", how="left")
    par = par.sort_values("t_avail", kind="stable").reset_index(drop=True)
    t_end = int(max(req.t_out.max(skipna=True) if len(req) else 0, req.t_issue_avail.max() if len(req) else 0,
                    par.t_avail.max() if len(par) else 0))
    full = Observations(sid, "joint_full", req, rep.reset_index(drop=True), par, t_end)
    return full.restricted(view) if view != "joint_full" else full


def load_truth(root, sid: str) -> Truth:
    ep = _table(root, "G0", "g0_episode", sid).iloc[0]
    sc = _table(root, "G0", "g0_scenario", sid).iloc[0]
    nan = float("nan")
    def opt(v):
        return nan if pd.isna(v) else float(v)
    factors = {k: (v.item() if hasattr(v, "item") else v) for k, v in sc.items()}
    factors.update(target_share=None if pd.isna(ep.target_share) else float(ep.target_share),
                   routing_policy=ep.routing_policy, mechanism=ep.mechanism,
                   n_requests_exposed_planned=int(ep.n_requests_exposed_planned))
    return Truth(sid, str(ep.kind), str(ep.condition), None if pd.isna(ep.node_uid) else str(ep.node_uid),
                 None if pd.isna(ep.target_uid) else str(ep.target_uid), int(ep.t_on_ps), int(ep.t_off_ps),
                 opt(ep.t_first_opportunity_ps), opt(ep.t_first_action_ps), int(ep.n_actions), factors)


def list_scenarios(root) -> list[str]:
    p = Path(root) / "view=G0" / "table=g0_episode"
    return sorted(d.name.split("=", 1)[1] for d in p.glob("scenario=*"))


def cost_records(root, sid: str) -> pd.DataFrame:
    """Per-request resource records for cost accounting (G0; used only to *count* resources up to an alarm, never by
    a detector): issue time, elementary pairs generated / wasted, aggregated BK attempts of the fast generator
    (successful heralds + failed attempts; not optical pulses)."""
    rq = _table(root, "G0", "g0_requests", sid)
    return pd.DataFrame({"request_id": rq.request_id.astype("int64"), "t_issue": rq.t_issue.astype("float64"),
                         "eg_success": rq.eg_success.fillna(0).astype("int64"),
                         "eg_fail": rq.eg_fail.fillna(0).astype("int64"),
                         "pairs_wasted": rq.pairs_wasted.fillna(0).astype("int64")})
