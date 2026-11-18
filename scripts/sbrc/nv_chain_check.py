"""Short-chain check of the NV profile against the Delft three-node experiments (docs/sbrc/03_nv_profile.md).

    python scripts/sbrc/nv_chain_check.py [--requests 60] [--out results/sbrc/nv_chain]

Chains of 1 and 2 links (2 and 3 nodes, one swap) with ``configs/nv_phenom_v2.yaml`` and the honest swap-failure
levels of the campaign, sequential requests (one at a time), causal signalling, no attack. Per configuration:

* elementary pair: heralded-pair fidelity at the herald (label), mean BK attempts per pair, mean time per pair
  (from the request start to the first herald, 1 link) -> elementary rate;
* delivered pair: F(Phi+) of the delivered state (per delivered pair: the conditioning of the experiments' "state
  fidelity" when every BSM outcome is accepted), fraction F > 0.5, latency from reservation start to delivery,
  success rate per request (swap-failure budget 2), storage time of the first pair before the swap (2 links).

Experimental references (primary sources, read 2026-11-18): Pompili et al., Science 372, 259 (2021): link
fidelities 0.81-0.82, entangling rates 9 Hz (Alice-Bob) and 7 Hz (Bob-Charlie), swapping F = 0.587(28) for BSM
outcome 00 and 0.551(13) averaged over outcomes, heralding rate 1/(40 s), memory N_1/e ~ 1843 attempts, timeout 450
attempts; Hermans et al., Nature 605, 663 (2022): memory N_1/e ~ 5300 attempts, timeout 1000 attempts, Alice-Charlie
state ~0.61 (estimated), teleportation F = 0.702(11) at 1/(117 s).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from qra.experiments.sequence_net import RunSpec, run_sequence  # noqa: E402
from qra.physical.params import load_profile  # noqa: E402

PS = 10**12


def chain(n_links: int, p_fail: float, n_req: int, seed: int) -> dict:
    g = nx.path_graph(n_links + 1)
    hw = load_profile(ROOT / "configs" / "nv_phenom_v2.yaml").with_(swap_success_prob=1.0 - p_fail)
    pairs = [(0, n_links)] * n_req
    spec = RunSpec(g, hw, pairs, seed=seed, window_ps=PS, slot_ps=2 * PS, signalling="causal", record_events=True)
    ctrl, _ = run_sequence(spec)
    rq = pd.DataFrame(ctrl.results())
    ev = pd.DataFrame(ctrl.event_log)
    her = ev[ev.kind == "EG_HERALD"]
    first = her.groupby("request_id").t_ps.min()
    start = rq.set_index("rid").t_start
    t_first = (first - start.reindex(first.index)).dropna() / PS
    store = []
    if n_links == 2:
        sw = ev[ev.kind == "SWAP"].groupby("request_id").t_ps.min()
        for rid, t_sw in sw.items():
            h = her[(her.request_id == rid) & (her.t_ps <= t_sw)].sort_values("t_ps")
            if len(h) >= 2:
                store.append((t_sw - h.t_ps.iloc[-2]) / PS)
    d = rq[rq.delivered == 1]
    return dict(links=n_links, p_fail=p_fail, requests=n_req, success=float((rq.outcome == "SUCCESS").mean()),
                link_label_F=float(her.label_fidelity.mean()), attempts_per_pair=float(her.n_attempts.mean()),
                time_first_pair_ms=float(t_first.mean() * 1e3), elementary_rate_hz=float(1.0 / t_first.mean()),
                delivered_F_mean=float(d.del_F_phi_plus.mean()), delivered_F_min=float(d.del_F_phi_plus.min()),
                frac_F_above_0_5=float((d.del_F_phi_plus > 0.5).mean()),
                latency_ms=float((d.latency_ps / PS).mean() * 1e3),
                storage_before_swap_ms=float(np.mean(store) * 1e3) if store else None)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", type=int, default=60)
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--out", default=str(ROOT / "results" / "sbrc" / "nv_chain"))
    args = ap.parse_args()
    rows = [chain(1, 0.0, args.requests, args.seed)]
    rows += [chain(2, pf, args.requests, args.seed) for pf in (0.0, 0.1, 0.2, 0.3)]
    df = pd.DataFrame(rows)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "nv_chain.csv", index=False)
    (out / "nv_chain.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    print(df.round(4).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
