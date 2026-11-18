"""Forward-model check outside the detector (docs/sbrc/02_protocol.md §4): Pauli eigenvalues per route length from
the delivered states (ground truth), the per-hop product model, the detector's causal reference, and kappa under
attack.

    python scripts/sbrc/forward_fit.py ROOT [ROOT ...] --out results/sbrc/final/analysis/forward_fit.csv

* Clean monitor runs: lambda_b(h) = mean over delivered pairs of h hops of the true eigenvalue (<XX>, -<YY>, <ZZ> from the
  Bell fidelities of the delivered state). Product model: log lambda(h) = log a + (h - 1) log s (one elementary-link
  factor a, one factor s per additional hop and swap), fitted by least squares on the means weighted by counts;
  reported: relative error per h.
* Detector reference: lambda0 that :func:`qra.benchmark.inference.parity_baseline` estimates from all the measured
  parities of the run, vs the true mean of the measured pairs.
* Attacks (operation_success, benign_integ): kappa = lambda(affected pairs) / lambda(same-h clean pairs) vs the forward
  prediction (0 for operation_success, 1 - p for the depolarizing fault).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sbrc_lib as L  # noqa: E402

from qra.benchmark import inference as inf  # noqa: E402


def eigen(rq: pd.DataFrame) -> pd.DataFrame:
    f1, f2, f3, f4 = (rq[c].astype(float) for c in ("del_F_phi_plus", "del_F_phi_minus", "del_F_psi_plus",
                                                      "del_F_psi_minus"))
    return pd.DataFrame({"XX": f1 - f2 + f3 - f4, "YY": f1 - f2 - f3 + f4, "ZZ": f1 + f2 - f3 - f4}, index=rq.index)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    ix = L.index(*args.roots)
    rows, ref_rows, kap_rows = [], [], []
    for _, x in ix[ix["mode"] == "monitor"].iterrows():
        rq = pd.read_parquet(Path(x.dir) / "requests.parquet")
        d = rq[(rq.delivered == 1) & rq.del_F_phi_plus.notna()].copy()
        if not len(d):
            continue
        lam = eigen(d)
        d = d.join(lam)
        d["affected"] = d.triggered > 0
        if x.condition == "none":
            for (h,), g in d.groupby(["hops"]):
                rows.append(dict(exposure=x.exposure, p_fail=x.p_fail, hops=int(h), n=len(g),
                                 **{b: float(g[b].mean()) for b in ("XX", "YY", "ZZ")}))
            m = d[d.verify_consumed.astype(bool) & d.basis.notna()]
            if len(m) >= 10:
                agree = np.array([int((-1 if (int(a) ^ int(b)) else 1) == {"XX": 1, "YY": -1, "ZZ": 1}[bs])
                                  for a, b, bs in zip(m.m_src, m.m_dst, m.basis)])
                lam0 = inf.parity_baseline(m.hops.to_numpy(), m.basis.to_numpy(object), agree, m.hops.to_numpy(),
                                           m.basis.to_numpy(object))
                true = np.array([m.loc[i, b] for i, b in zip(m.index, m.basis)])
                ref_rows.append(dict(exposure=x.exposure, p_fail=x.p_fail, seed=x.seed, n=len(m),
                                     lam0_mean=float(lam0.mean()), true_mean=float(true.mean())))
        elif x.condition == "operation_success":
            a = d[d.affected]
            for (h,), g in a.groupby(["hops"]):
                kap_rows.append(dict(exposure=x.exposure, p_fail=x.p_fail, hops=int(h), n=len(g),
                                     **{b: float(g[b].mean()) for b in ("XX", "YY", "ZZ")}))
    lamdf = pd.DataFrame(rows)
    if not len(lamdf):
        print("no clean deliveries")
        return 1
    agg = lamdf.groupby(["exposure", "p_fail", "hops"]).apply(
        lambda g: pd.Series({"n": g.n.sum(), **{b: np.average(g[b], weights=g.n) for b in ("XX", "YY", "ZZ")}})) \
        .reset_index()
    fit_rows = []
    for (exp, pf), g in agg.groupby(["exposure", "p_fail"]):
        g = g[g.n >= 20]
        for b in ("XX", "YY", "ZZ"):
            y = np.log(np.clip(g[b].to_numpy(), 1e-6, None))
            X = np.c_[np.ones(len(g)), g.hops.to_numpy() - 1]
            w = np.sqrt(g.n.to_numpy())
            coef, *_ = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)
            pred = np.exp(X @ coef)
            for h, obs, pr, n in zip(g.hops, g[b], pred, g.n):
                fit_rows.append(dict(exposure=exp, p_fail=pf, basis=b, hops=int(h), n=int(n), observed=float(obs),
                                     predicted=float(pr), rel_err=float(abs(obs - pr) / obs),
                                     link_factor=float(np.exp(coef[0])), hop_factor=float(np.exp(coef[1]))))
    fit = pd.DataFrame(fit_rows)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fit.to_csv(out, index=False)
    pd.DataFrame(ref_rows).to_csv(out.with_name("forward_reference.csv"), index=False)
    print(fit.groupby(["exposure", "p_fail", "basis"]).agg(max_rel_err=("rel_err", "max"),
                                                             hop_factor=("hop_factor", "first"),
                                                             max_hops=("hops", "max")).round(3).to_string())
    k = pd.DataFrame(kap_rows)
    if len(k):
        kk = k.merge(agg, on=["exposure", "p_fail", "hops"], suffixes=("_att", "_clean"))
        for b in ("XX", "YY", "ZZ"):
            kk[f"kappa_{b}"] = kk[f"{b}_att"] / kk[f"{b}_clean"]
        kk.to_csv(out.with_name("forward_kappa.csv"), index=False)
        tot = kk.n_att.sum()
        print("operation_success kappa (pair-weighted):",
              {b: round(float((kk[f"kappa_{b}"] * kk.n_att).sum() / tot), 3) for b in ("XX", "YY", "ZZ")}, "n =", tot)
    r = pd.DataFrame(ref_rows)
    if len(r):
        r["abs_err"] = (r.lam0_mean - r.true_mean).abs()
        print(r.groupby(["exposure", "p_fail"]).abs_err.agg(["mean", "max"]).round(3).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
