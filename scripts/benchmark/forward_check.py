"""Check the forward model of qra.benchmark.forward against simulated ground truth (docs/benchmark/00_protocol.md §5).

Uses the true delivered states (G0 ``DELIVERY`` correlators; validation only) of a benchmark campaign:

1. composition without attack: per profile and hop count h, the mean Pauli eigenvalues lambda(h) of clean
   deliveries (none scenarios, and outside the episode elsewhere) are compared with the multiplicative per-hop form
   log lambda(h) = log a + h log b fitted on all h (exact for identical, time-independent Pauli components); the
   residuals and the per-request spread measure how far a per-route constant is from the storage-time-dependent
   NV channels;
2. known defects: for pairs delivered in the episode through the faulty / attacked node (from the target, for
   the attack), the empirical ratio kappa = lambda / lambda0(h) against the prediction (operation_success with an
   executed action: 0; benign gate degradation of probability p: 1 - p).

Usage: python scripts/benchmark/forward_check.py <dataset root> [...] --out results/benchmark/forward_check
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from qra.benchmark import data as D  # noqa: E402
from qra.benchmark.mdtable import md_table  # noqa: E402


def deliveries(root: Path, sid: str) -> pd.DataFrame:
    ev = pd.read_parquet(root / "view=G0" / "table=g0_events" / f"scenario={sid}",
                         columns=["t_ps", "kind", "request_id", "node", "g0_executed", "g0_correlators"])
    rq = pd.read_parquet(root / "view=G0" / "table=g0_requests" / f"scenario={sid}",
                         columns=["request_id", "src", "route", "hops", "t_issue"])
    dl = ev[(ev.kind == "DELIVERY") & ev.g0_correlators.notna()].drop_duplicates("request_id")
    c = dl.g0_correlators.str.split(",", expand=True).astype(float)
    dl = dl.assign(lx=c[0].to_numpy(), ly=-c[1].to_numpy(), lz=c[2].to_numpy())
    attacked = set(ev[(ev.kind == "SWAP") & ev.g0_executed.fillna(False).astype(bool)].request_id)
    dl = dl.merge(rq, on="request_id", how="left")
    dl["attacked"] = dl.request_id.isin(attacked)
    return dl[["request_id", "t_ps", "src", "route", "hops", "t_issue", "lx", "ly", "lz", "attacked"]]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for r in a.roots:
        root = Path(r)
        for sid in D.list_scenarios(root):
            tr = D.load_truth(root, sid)
            sc = pd.read_parquet(root / "view=G0" / "table=g0_scenario" / f"scenario={sid}").iloc[0]
            side = pd.read_json(root / "_index" / f"scenario={sid}.json.manifest.json", typ="series")
            hw = side["spec"]["hardware"]["params"]
            prof = hw["name"] if hw["name"] == "ideal" else f"{hw['name']}_p{hw['swap_success_prob']:g}"
            ep = pd.read_parquet(root / "view=G0" / "table=g0_episode" / f"scenario={sid}").iloc[0]
            dl = deliveries(root, sid)
            in_ep = (dl.t_issue >= tr.t_on) & (dl.t_issue < tr.t_off)
            node = None if pd.isna(ep.node) else int(ep.node)
            target = None if pd.isna(ep.target) else int(ep.target)
            through = dl.route.fillna("").map(lambda s: node is not None and str(node) in s.split("-")[1:-1])
            cls = np.where(tr.kind == "none", "clean",
                           np.where(~in_ep, "clean",
                                    np.where(through & ((dl.src == target) | (tr.kind == "benign")), "affected", "other")))
            dl = dl.assign(campaign=sc.campaign, scenario_id=sid, profile=prof, family=sc.topology_family,
                           condition=tr.condition, cls=cls,
                           benign_prob=float(ep.benign_prob) if not pd.isna(ep.benign_prob) else np.nan)
            rows.append(dl)
    df = pd.concat(rows, ignore_index=True)
    clean = df[df.cls == "clean"]
    base = clean.groupby(["profile", "hops"])[["lx", "ly", "lz"]].agg(["mean", "std", "count"])
    base.columns = ["_".join(c) for c in base.columns]
    base = base.reset_index()
    # multiplicative per-hop fit, per profile and axis
    fits = []
    for prof, g in base.groupby("profile"):
        for ax in ("lx", "ly", "lz"):
            ok = g[f"{ax}_mean"] > 1e-6
            h, y = g.hops[ok].to_numpy(float), np.log(g[f"{ax}_mean"][ok].to_numpy())
            w = g[f"{ax}_count"][ok].to_numpy(float)
            if len(h) >= 2:
                A = np.c_[np.ones_like(h), h]
                coef = np.linalg.lstsq(A * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
                pred = np.exp(A @ coef)
                for hh, obs_, pr, n in zip(h, np.exp(y), pred, w):
                    fits.append(dict(profile=prof, axis=ax, hops=int(hh), lambda_obs=obs_, lambda_fit=pr,
                                     rel_err=(obs_ - pr) / pr, n=int(n), per_hop_factor=float(np.exp(coef[1]))))
    fits = pd.DataFrame(fits)
    # defects: kappa = lambda / lambda0(h)
    lam0 = clean.groupby(["profile", "hops"])[["lx", "ly", "lz"]].mean()
    aff = df[df.cls == "affected"].join(lam0, on=["profile", "hops"], rsuffix="0")
    for ax in ("lx", "ly", "lz"):
        aff[f"k_{ax}"] = aff[ax] / aff[f"{ax}0"]
    aff["kappa"] = aff[["k_lx", "k_ly", "k_lz"]].mean(axis=1)
    aff["kappa_pred"] = np.where(aff.condition == "operation_success", np.where(aff.attacked, 0.0, 1.0),
                                 np.where(aff.condition == "benign_integ", 1 - aff.benign_prob, 1.0))
    defects = aff.groupby(["profile", "condition", "attacked"]).agg(
        n=("kappa", "size"), kappa_mean=("kappa", "mean"), kappa_pred_mean=("kappa_pred", "mean"),
        abs_err=("kappa", lambda s: float(np.mean(np.abs(s - aff.loc[s.index, "kappa_pred"]))))).reset_index()
    base.to_csv(out / "clean_lambda_by_hops.csv", index=False)
    fits.to_csv(out / "composition_fit.csv", index=False)
    defects.to_csv(out / "defect_kappa.csv", index=False)
    with open(out / "forward_check.md", "w", encoding="utf-8") as fh:
        fh.write("# Forward-model check (generated by scripts/benchmark/forward_check.py)\n\n")
        fh.write("## Clean deliveries: mean Pauli eigenvalues by hop count\n\n")
        fh.write(md_table(base, 4) + "\n\n")
        fh.write("## Multiplicative per-hop fit (log-linear in h)\n\n")
        fh.write(md_table(fits, 4) + "\n\n")
        fh.write("## Known defects: kappa = lambda / lambda0(h), observed vs predicted\n\n")
        fh.write(md_table(defects, 4) + "\n")
    print(defects.round(3).to_string())
    print(fits.groupby(["profile", "axis"]).rel_err.agg(lambda s: np.max(np.abs(s))).round(3))
    return 0


if __name__ == "__main__":
    sys.exit(main())
