"""Monitoring and detection of malicious repeaters from *observable* data only.

Nothing here reads simulator ground truth (attacker ids, decisions, true states) except to score the
detectors afterwards. The observables are:

* per-request outcome at the end nodes (delivered / not delivered, latency);
* per-node *reported* swap results (what each repeater announced: success or failure) — available to an
  operator that collects control-plane logs, but *not* the physical cause of a failure;
* tomography samples of delivered pairs: each sampled pair is measured once in a randomly chosen
  correlator basis (XX, YY or ZZ) and consumed. Samples are drawn from the delivered state's Bell
  fidelities (exact for Bell-diagonal states, and exact for the XX/YY/ZZ correlators of any state,
  which are all a fidelity estimate uses).

Detectors
---------
QST     fidelity estimate F^ = (1 + <XX> - <YY> + <ZZ>)/4 from sampled parities; alarm if the one-sided
        lower confidence bound of (F_ref - F^) exceeds `delta`.
QST_SRC the same test per request source (samples grouped by initiator), Bonferroni over sources.
AGG     network-wide success rate in the monitored epoch vs the reference epoch (one-sided Fisher test).
SRC     per-source success rate vs reference (one-sided Fisher, Bonferroni over sources).
NODE    per-node reported swap-failure ratio vs the calibrated natural failure probability
        (one-sided binomial, Bonferroni over nodes) -> node-level attribution.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

BASES = ("XX", "YY", "ZZ")


def correlators(f_phip, f_phim, f_psip, f_psim):
    xx = f_phip - f_phim + f_psip - f_psim
    yy = -f_phip + f_phim + f_psip - f_psim
    zz = f_phip + f_phim - f_psip - f_psim
    return xx, yy, zz


def sample_tomography(df_delivered: pd.DataFrame, rng: np.random.Generator) -> pd.DataFrame:
    """One single-shot measurement per sampled pair, in a uniformly random correlator basis."""
    xx, yy, zz = correlators(df_delivered.del_F_phi_plus.values, df_delivered.del_F_phi_minus.values,
                             df_delivered.del_F_psi_plus.values, df_delivered.del_F_psi_minus.values)
    basis = rng.integers(0, 3, size=len(df_delivered))
    expv = np.choose(basis, [xx, yy, zz])
    p_plus = np.clip((1 + expv) / 2, 0, 1)
    outcome = np.where(rng.random(len(df_delivered)) < p_plus, 1, -1)
    return pd.DataFrame({"rid": df_delivered.rid.values, "basis": basis, "parity": outcome})


def fidelity_from_samples(samples: pd.DataFrame) -> tuple[float, float]:
    """Return (F^, standard error) from single-shot correlator samples."""
    est, var = [], []
    for b, sign in ((0, 1), (1, -1), (2, 1)):
        x = samples.parity[samples.basis == b].values
        if len(x) == 0:
            return np.nan, np.nan
        est.append(sign * x.mean())
        var.append((1 - x.mean() ** 2) / len(x) if len(x) > 0 else np.inf)
    f = (1 + sum(est)) / 4
    se = np.sqrt(sum(var)) / 4
    return float(f), float(se)


def qst_alarm(ref: pd.DataFrame, mon: pd.DataFrame, delta: float = 0.05, alpha: float = 0.01) -> dict:
    f_r, se_r = fidelity_from_samples(ref)
    f_m, se_m = fidelity_from_samples(mon)
    if np.isnan(f_r) or np.isnan(f_m):
        return dict(F_ref=f_r, F_mon=f_m, alarm=False, z=np.nan)
    z = ((f_r - f_m) - delta) / np.sqrt(se_r**2 + se_m**2 + 1e-12)
    return dict(F_ref=f_r, F_mon=f_m, alarm=bool(z > stats.norm.ppf(1 - alpha)), z=float(z))


def qst_src_alarm(ref: pd.DataFrame, mon: pd.DataFrame, mon_src: pd.Series, delta: float = 0.05,
                  alpha: float = 0.01, min_samples: int = 6) -> dict:
    """Per-source tomography: mon_src maps each monitored sample's rid to its source."""
    f_r, se_r = fidelity_from_samples(ref)
    if np.isnan(f_r):
        return dict(flagged_sources=[], alarm=False)
    mon = mon.assign(src=mon.rid.map(mon_src))
    groups = [(s, g) for s, g in mon.groupby("src") if len(g) >= min_samples]
    m = max(1, len(groups))
    flagged = []
    for s, g in groups:
        f_m, se_m = fidelity_from_samples(g)
        if np.isnan(f_m):
            continue
        # floor the per-source SE at that of a single sample per basis to avoid zero-variance artefacts
        se = np.sqrt(se_r**2 + max(se_m, 0.25 * np.sqrt(3 / len(g)))**2)
        if ((f_r - f_m) - delta) / se > stats.norm.ppf(1 - alpha / m):
            flagged.append(s)
    return dict(flagged_sources=flagged, alarm=bool(flagged))


def agg_alarm(ref_success: np.ndarray, mon_success: np.ndarray, alpha: float = 0.01) -> dict:
    a, b = int(ref_success.sum()), len(ref_success)
    c, d = int(mon_success.sum()), len(mon_success)
    p = stats.fisher_exact([[a, b - a], [c, d - c]], alternative="greater").pvalue if b and d else 1.0
    return dict(T_ref=a / max(b, 1), T_mon=c / max(d, 1), p=p, alarm=bool(p < alpha))


def src_alarm(ref: pd.DataFrame, mon: pd.DataFrame, alpha: float = 0.01) -> dict:
    srcs = sorted(set(mon.src))
    flagged = []
    m = max(1, len(srcs))
    for s in srcs:
        r, q = ref[ref.src == s].success.values, mon[mon.src == s].success.values
        if len(r) == 0 or len(q) == 0:
            continue
        p = stats.fisher_exact([[r.sum(), len(r) - r.sum()], [q.sum(), len(q) - q.sum()]],
                               alternative="greater").pvalue
        if p < alpha / m:
            flagged.append(s)
    return dict(flagged_sources=flagged, alarm=bool(flagged))


def node_alarm(swaps: pd.DataFrame, p_fail_natural: float, alpha: float = 0.01, min_swaps: int = 5) -> dict:
    """swaps: rows with columns node, reported_success (observable)."""
    g = swaps.groupby("node").reported_success.agg(["size", "sum"])
    g = g[g["size"] >= min_swaps]
    m = max(1, len(g))
    flagged = []
    for node, row in g.iterrows():
        fails = int(row["size"] - row["sum"])
        p = stats.binomtest(fails, int(row["size"]), p_fail_natural, alternative="greater").pvalue
        if p < alpha / m:
            flagged.append(node)
    return dict(flagged_nodes=flagged, alarm=bool(flagged), n_nodes_tested=len(g))


def prf(flagged: set, truth: set, universe: set) -> dict:
    tp = len(flagged & truth)
    fp = len(flagged - truth)
    fn = len(truth - flagged)
    tn = len(universe - flagged - truth)
    prec = tp / (tp + fp) if tp + fp else np.nan
    rec = tp / (tp + fn) if tp + fn else np.nan
    f1 = 2 * prec * rec / (prec + rec) if prec and rec and not np.isnan(prec) and not np.isnan(rec) else 0.0
    return dict(tp=tp, fp=fp, fn=fn, tn=tn, precision=prec, recall=rec, f1=f1,
                fpr=fp / (fp + tn) if fp + tn else np.nan)
