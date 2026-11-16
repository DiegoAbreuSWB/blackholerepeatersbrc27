"""Audit A4: executable physics checks. Writes results/audit/physics/.

Parts (run separately):
  units      channel objects actually built for configs/realistic.yaml (attenuation, distance, loss, delays)
  regimes    fast vs photonic Barrett-Kok outside the single regime covered by the unit tests
  sweeps     monotonicity of success / latency / fidelity with link length and coherence time (A—R—B, fast)
  label      ResourceManager fidelity label vs true delivered fidelity in the stored level-C runs
Usage: python scripts/audit/physics_checks.py <part> [...]
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp, mannwhitneyu

from qra.experiments.sequence_net import RunSpec, build_topology, run_sequence
from qra.physical.params import load_profile
from qra.quantum.fast_generation import bk_attempt_probs

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "audit" / "physics"
REAL = load_profile(ROOT / "configs" / "realistic.yaml")


def part_units():
    from sequence.constants import SPEED_OF_LIGHT
    from sequence.topology.router_net_topo import RouterNetTopo
    topo = build_topology(nx.path_graph(3), REAL, seed=1)
    topo.get_timeline().init()          # channel loss and delay are computed at init
    rows = []
    for node in topo.get_nodes_by_type(RouterNetTopo.QUANTUM_ROUTER):
        for dst, qc in node.qchannels.items():
            rows.append(dict(kind="quantum", src=node.name, dst=dst, attenuation_db_per_m=qc.attenuation,
                             distance_m=qc.distance, loss=qc.loss, delay_ps=qc.delay,
                             light_speed_m_per_ps=qc.light_speed))
        for dst, cc in node.cchannels.items():
            rows.append(dict(kind="classical", src=node.name, dst=dst, distance_m=cc.distance, delay_ps=cc.delay))
        ma = node.get_components_by_type("MemoryArray")[0]
        m0 = ma[0]
        rows.append(dict(kind="memory", src=node.name, efficiency=m0.efficiency, raw_fidelity=m0.raw_fidelity,
                         frequency_hz=m0.frequency, coherence_time_s=m0.coherence_time, n_memories=len(ma.memories)))
    for bsm_node in topo.get_nodes_by_type(RouterNetTopo.BSM_NODE):
        bsm = bsm_node.get_components_by_type("SingleAtomBSM")[0]
        for d in bsm.detectors:
            rows.append(dict(kind="detector", src=bsm_node.name, efficiency=d.efficiency, dark_count_hz=d.dark_count,
                             time_resolution_ps=d.time_resolution))
    df = pd.DataFrame(rows)
    df.to_csv(OUT / "units_realistic.csv", index=False)
    half = REAL.link_length_km * 1e3 / 2
    exp = dict(SPEED_OF_LIGHT_m_per_ps=SPEED_OF_LIGHT,
               intended_attenuation_db_per_m=REAL.attenuation_db_per_km / 1e3,
               intended_half_link_m=half,
               intended_half_link_loss=1 - 10 ** (-REAL.attenuation_db_per_km * half / 1e3 / 10),
               intended_half_link_delay_ps=half / SPEED_OF_LIGHT,
               intended_router_router_cc_delay_ps=2 * half / SPEED_OF_LIGHT,
               eta_link=REAL.memory_efficiency * 10 ** (-REAL.attenuation_db_per_km * half / 1e3 / 10) * REAL.detector_efficiency,
               p_success_per_attempt=bk_attempt_probs(REAL.memory_efficiency * 10 ** (-REAL.attenuation_db_per_km * half / 1e3 / 10)
                                                      * REAL.detector_efficiency)[0])
    (OUT / "units_expected.json").write_text(json.dumps(exp, indent=2), encoding="utf-8")
    print(df.to_string())
    print(json.dumps(exp, indent=1))


REGIMES = {
    # name: (overrides, n_requests photonic, n_requests fast)
    "nominal_realistic": (dict(), 40, 300),
    "long_20km_mem0.5": (dict(link_length_km=20.0, memory_efficiency=0.5), 80, 300),
    "short_0.2km_mem0.9_det0.95": (dict(link_length_km=0.2, memory_efficiency=0.9, detector_efficiency=0.95), 200, 300),
    "dark_1e4Hz_mem0.5": (dict(memory_efficiency=0.5, dark_count_hz=1e4), 120, 300),
    "dark_1e6Hz_mem0.5": (dict(memory_efficiency=0.5, dark_count_hz=1e6), 120, 300),
}


def one_link(hw, n, seed):
    ctrl, _ = run_sequence(RunSpec(nx.path_graph(2), hw, [(0, 1)] * n, seed=seed, swap_failure_budget=None,
                                   window_ps=10**12, slot_ps=10**12))
    return pd.DataFrame(ctrl.results())


def part_regimes(names=None):
    rows = []
    for name, (ov, n_ph, n_fa) in REGIMES.items():
        if names and name not in names:
            continue
        res = {}
        for gm, n, seed in (("photonic", n_ph, 21), ("fast", n_fa, 22)):
            hw = REAL.with_(generation_model=gm, t_coherence_s=0.0, **ov)   # None crashes run_sequence (finding)
            t0 = time.time()
            df = one_link(hw, n, seed)
            df["gm"], df["regime"] = gm, name
            df.to_csv(OUT / f"regime_{name}_{gm}.csv.gz", index=False, compression="gzip")
            res[gm] = (df, time.time() - t0)
        ph, fa = res["photonic"][0], res["fast"][0]
        eta = hw.memory_efficiency * 10 ** (-hw.attenuation_db_per_km * hw.link_length_km / 2 / 10) * hw.detector_efficiency
        p_s = bk_attempt_probs(eta)[0]
        okp, okf = ph[ph.outcome == "SUCCESS"], fa[fa.outcome == "SUCCESS"]
        us = lambda v: np.round(np.asarray(v, float) / 1e6)
        rows.append(dict(
            regime=name, eta=eta, p_success_analytic=p_s, expected_attempts=1 / p_s,
            n_photonic=len(ph), n_fast=len(fa), succ_photonic=(ph.outcome == "SUCCESS").mean(),
            succ_fast=(fa.outcome == "SUCCESS").mean(),
            attempts_photonic=(okp.eg_fail.mean() + 1), attempts_fast=(okf.eg_fail.mean() + 1),
            lat_ms_photonic=okp.latency_ps.mean() / 1e9, lat_ms_fast=okf.latency_ps.mean() / 1e9,
            lat_ks_p=ks_2samp(us(okp.latency_ps), us(okf.latency_ps)).pvalue if len(okp) > 5 else np.nan,
            attempts_mw_p=mannwhitneyu(okp.eg_fail, okf.eg_fail).pvalue if len(okp) > 5 else np.nan,
            F_photonic_mean=okp.del_F_phi_plus.mean(), F_photonic_min=okp.del_F_phi_plus.min(),
            F_fast_mean=okf.del_F_phi_plus.mean(), F_fast_min=okf.del_F_phi_plus.min(),
            wall_s_photonic=res["photonic"][1], wall_s_fast=res["fast"][1]))
        print(rows[-1], flush=True)
        prev = OUT / "regimes_summary.csv"
        old = pd.read_csv(prev) if prev.exists() else pd.DataFrame()
        if not old.empty:
            old = old[old.regime != name]
        pd.concat([old, pd.DataFrame([rows[-1]])], ignore_index=True).to_csv(prev, index=False)


def part_sweeps():
    rows = []
    g = nx.path_graph(3)
    for L in (0.5, 1, 2, 5, 10, 20, 40):
        hw = REAL.with_(link_length_km=float(L))
        ctrl, _ = run_sequence(RunSpec(g, hw, [(0, 2)] * 40, seed=5, swap_failure_budget=2,
                                       window_ps=10**12, slot_ps=10**12))
        df = pd.DataFrame(ctrl.results())
        ok = df[df.outcome == "SUCCESS"]
        rows.append(dict(sweep="length_km", value=L, success=(df.outcome == "SUCCESS").mean(),
                         eg_success_mean=df.eg_success.mean(), eg_fail_mean=df.eg_fail.mean(),
                         latency_ms=ok.latency_ps.mean() / 1e9, F_mean=ok.get('del_F_phi_plus', pd.Series(dtype=float)).mean(),
                         useful=(df.get('above_threshold', pd.Series(0, index=df.index)) == 1).mean()))
        print(rows[-1], flush=True)
    for T in (0.01, 0.03, 0.1, 0.3, 1.0, 0.0):
        hw = REAL.with_(t_coherence_s=T)
        ctrl, _ = run_sequence(RunSpec(g, hw, [(0, 2)] * 40, seed=5, swap_failure_budget=2,
                                       window_ps=10**12, slot_ps=10**12))
        df = pd.DataFrame(ctrl.results())
        ok = df[df.outcome == "SUCCESS"]
        rows.append(dict(sweep="t_coherence_s", value=T if T else np.inf,
                         success=(df.outcome == "SUCCESS").mean(), eg_success_mean=df.eg_success.mean(),
                         eg_fail_mean=df.eg_fail.mean(), latency_ms=ok.latency_ps.mean() / 1e9,
                         F_mean=ok.get('del_F_phi_plus', pd.Series(dtype=float)).mean(),
                         useful=(df.get('above_threshold', pd.Series(0, index=df.index)) == 1).mean()))
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(OUT / "sweeps.csv", index=False)


def part_label():
    frames = [pd.read_csv(f, usecols=["outcome", "del_F_phi_plus", "del_label_fidelity", "hops", "epoch", "series"])
              for f in sorted((ROOT / "results" / "raw" / "replication" / "C").glob("*.csv.gz"))]
    df = pd.concat(frames, ignore_index=True)
    ok = df[df.outcome == "SUCCESS"].copy()
    ok["gap"] = ok.del_label_fidelity - ok.del_F_phi_plus
    by_h = ok.groupby("hops").agg(n=("gap", "size"), F_true=("del_F_phi_plus", "mean"),
                                  F_label=("del_label_fidelity", "mean"), gap_mean=("gap", "mean"),
                                  gap_abs_max=("gap", lambda g: g.abs().max()),
                                  true_below_half=("del_F_phi_plus", lambda f: (f < 0.5).mean()),
                                  label_below_half=("del_label_fidelity", lambda f: (f < 0.5).mean()))
    by_h.to_csv(OUT / "label_vs_true_C.csv")
    corr = np.corrcoef(ok.del_label_fidelity, ok.del_F_phi_plus)[0, 1]
    disagree = ((ok.del_label_fidelity >= 0.5) != (ok.del_F_phi_plus >= 0.5)).mean()
    s = dict(n_delivered=len(ok), pearson=corr, share_threshold_disagreement=disagree,
             mean_gap=ok.gap.mean())
    (OUT / "label_vs_true_C.json").write_text(json.dumps(s, indent=2), encoding="utf-8")
    print(by_h.to_string())
    print(s)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    part = sys.argv[1]
    {"units": part_units, "sweeps": part_sweeps, "label": part_label}.get(part, lambda: part_regimes(sys.argv[2:]))()
