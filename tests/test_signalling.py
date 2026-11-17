"""Front B of docs/ids/07_implementation_contracts.md: causal signalling, the G0 event log, concurrent traffic
and the attack epoch (``qra.experiments.sequence_net``). Every option is off by default and the defaults
reproduce the stored scenarios bit for bit (the full subset is checked by scripts/audit/repro_subset.py)."""
from __future__ import annotations

import io
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
import pytest
from scipy.stats import fisher_exact
from sequence.constants import SPEED_OF_LIGHT

from qra.experiments import sequence_net
from qra.experiments.sequence_net import EVENT_KEYS, RunSpec, node_name, run_sequence
from qra.monitoring.detectors import correlators
from qra.physical.params import HardwareProfile, load_profile

ROOT = Path(__file__).resolve().parents[1]

# the contract table, verbatim (independent of the module's constants)
CONTRACT_KEYS = ["t_ps", "kind", "request_id", "node", "peer", "src", "dst", "route", "approved", "n_attempts",
                 "label_fidelity", "reported_success", "meas_bits", "outcome", "latency_ps", "g0_natural_success",
                 "g0_decided", "g0_executed", "g0_stage", "g0_f_phi_plus", "g0_concurrence", "g0_correlators",
                 "g0_outcome_true"]
CONTRACT_KINDS = {"REQUEST_ISSUED", "RSVP_RESULT", "EG_HERALD", "SWAP", "SWAP_RESULT_RECEIVED", "DELIVERY",
                  "OUTCOME_KNOWN", "TEARDOWN"}
OUTCOMES = {"SUCCESS", "FAIL_SWAP", "TIMEOUT", "REJECTED", "NO_ROUTE"}
# the only kinds that may carry each key (None everywhere else)
KEY_KINDS = {"src": {"REQUEST_ISSUED"}, "dst": {"REQUEST_ISSUED"}, "route": {"REQUEST_ISSUED"},
             "approved": {"RSVP_RESULT"}, "n_attempts": {"EG_HERALD"}, "label_fidelity": {"EG_HERALD", "DELIVERY"},
             "reported_success": {"SWAP", "SWAP_RESULT_RECEIVED"}, "meas_bits": {"SWAP"},
             "outcome": {"OUTCOME_KNOWN"}, "latency_ps": {"OUTCOME_KNOWN"},
             "g0_natural_success": {"SWAP"}, "g0_decided": {"SWAP"}, "g0_executed": {"SWAP"}, "g0_stage": {"SWAP"},
             "g0_f_phi_plus": {"DELIVERY"}, "g0_concurrence": {"DELIVERY"}, "g0_correlators": {"DELIVERY"},
             "g0_outcome_true": {"OUTCOME_KNOWN"}}

HW = HardwareProfile(swap_success_prob=0.6)


def d_ps(g, a, b, hw) -> int:
    """hops * L / c in ps (0 at the same node), the contract's signalling delay."""
    hops = nx.shortest_path_length(g, a, b)
    return 0 if hops == 0 else max(1, int(round(hops * hw.link_length_km * 1e3 / SPEED_OF_LIGHT)))


def idx(name: str) -> int:
    return int(name[1:])


def run(g, pairs, hw=HW, seed=4, **kw):
    ctrl, _ = run_sequence(RunSpec(g, hw, pairs, seed=seed, **kw))
    return ctrl, pd.DataFrame(ctrl.results()), pd.DataFrame(ctrl.event_log, columns=CONTRACT_KEYS)


def same_results(a: list[dict], b: list[dict]) -> bool:
    return [sorted(r.items(), key=str) for r in a] == [sorted(r.items(), key=str) for r in b]


ABORT = {2: dict(variant="abort", targets=frozenset({"n0"}), intensity=0.5, seed=3)}
PAIRS = [(0, 4), (4, 0), (0, 3), (1, 4)] * 4


# ---------------------------------------------------------------------------------------------
# Defaults: bit-identical, with or without the event log
# ---------------------------------------------------------------------------------------------
def test_new_fields_default_to_the_original_behaviour():
    spec = RunSpec(nx.path_graph(2), HW, [(0, 1)], seed=1)
    assert (spec.signalling, spec.issue_times_ps, spec.attack_start_ps, spec.attack_end_ps, spec.record_events) \
        == ("omniscient", None, None, None, False)
    ctrl, df, ev = run(nx.path_graph(3), [(0, 2)] * 3)
    assert ctrl.event_log == [] and "t_outcome_known_ps" not in df and "latency_known_ps" not in df


@pytest.mark.parametrize("level,topo,param", [("C", "ba", 3), ("B_crn", "er", 0.1)])
def test_stored_scenario_reproduced_with_event_recording(monkeypatch, level, topo, param):
    """A stored scenario regenerated with record_events=True is identical to the stored file (same CSV round
    trip and comparison as scripts/audit/repro_subset.py), so recording changes no result."""
    from qra.experiments.replication import LEVEL_PROFILES, make_scenario, run_level, series_name
    stored_path = ROOT / "results" / "raw" / "replication" / level / f"{series_name(topo, param)}_n12_s0.csv.gz"
    if not stored_path.exists():
        pytest.skip(f"stored scenario {stored_path} not available")
    original = sequence_net.run_sequence
    logs = []

    def recording(spec, trace=False):
        spec.record_events = True
        ctrl, tr = original(spec, trace)
        logs.append(ctrl.event_log)
        return ctrl, tr

    monkeypatch.setattr(sequence_net, "run_sequence", recording)
    prof = LEVEL_PROFILES[level]
    hw = load_profile(ROOT / prof[0]).with_(**prof[1])
    scn = make_scenario(topo, param, 12, 0, frac=0.2, placement="random")
    df = run_level(level, scn, hw, intensity=0.5, variant="abort", window_ps=prof[2])
    df["intensity"], df["variant"], df["frac"], df["placement"] = 0.5, "abort", 0.2, "random"
    assert len(logs) == 1 and len(logs[0]) > 0
    buf = io.StringIO()
    df.to_csv(buf, index=False)
    new = pd.read_csv(io.StringIO(buf.getvalue())).drop(columns=["wall_s"], errors="ignore")
    stored = pd.read_csv(stored_path).drop(columns=["wall_s"], errors="ignore")
    assert set(new) == set(stored) and len(new) == len(stored)
    for c in stored:
        a, b = stored[c], new[c]
        if pd.api.types.is_numeric_dtype(a) and pd.api.types.is_numeric_dtype(b):
            assert np.array_equal(a.to_numpy(float), b.to_numpy(float), equal_nan=True), c
        else:
            assert ((a.isna() & b.isna()) | (a.astype(str) == b.astype(str))).all(), c


@pytest.mark.parametrize("signalling", ["omniscient", "causal"])
@pytest.mark.parametrize("hw,policies", [
    (HW, ABORT),
    (HW, {2: dict(variant="operation", report_success=True, targets=frozenset({"n0"}), seed=1)}),
    (HW, {2: dict(variant="control", control_mode="drop", intensity=0.5, targets=frozenset({"n0"}), seed=2)}),
    (load_profile(ROOT / "configs" / "realistic.yaml").with_(memory_efficiency=0.5), {}),
])
def test_record_events_changes_no_result(signalling, hw, policies):
    kw = dict(policies=policies, signalling=signalling, window_ps=10**10, slot_ps=2 * 10**10)
    c0, df0, _ = run(nx.path_graph(5), PAIRS[:10], hw, **kw)
    c1, df1, ev1 = run(nx.path_graph(5), PAIRS[:10], hw, record_events=True, **kw)
    assert same_results(c0.results(), c1.results())
    assert c0.swap_log == c1.swap_log
    assert len(ev1) > 0 and c0.event_log == []


# ---------------------------------------------------------------------------------------------
# Event-log contract
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("signalling", ["omniscient", "causal"])
def test_event_log_rows_follow_the_contract(signalling):
    g = nx.path_graph(5)
    g.add_node(9)                                             # isolated: NO_ROUTE requests
    pairs = PAIRS[:8] + [(0, 9)]
    ctrl, df, ev = run(g, pairs, policies=ABORT, signalling=signalling, record_events=True)
    assert list(EVENT_KEYS) == CONTRACT_KEYS
    assert all(list(row) == CONTRACT_KEYS for row in ctrl.event_log)
    assert set(ev.kind) == CONTRACT_KINDS
    t = [row["t_ps"] for row in ctrl.event_log]
    assert all(isinstance(x, int) for x in t) and t == sorted(t)
    for row in ctrl.event_log:
        for key, kinds in KEY_KINDS.items():
            if row["kind"] not in kinds:
                assert row[key] is None, (key, row)
        assert row["request_id"] is not None and row["node"] is not None
    # truth-bearing kinds carry all of their ground truth (and only there, checked above)
    swaps, dels = ev[ev.kind == "SWAP"], ev[ev.kind == "DELIVERY"]
    assert swaps[["g0_natural_success", "g0_decided", "g0_executed", "reported_success"]].notna().all().all()
    assert dels[["g0_f_phi_plus", "g0_concurrence", "g0_correlators", "label_fidelity"]].notna().all().all()
    assert ev[ev.kind == "OUTCOME_KNOWN"].g0_outcome_true.notna().all()
    if signalling == "omniscient":
        assert (ev[ev.kind == "OUTCOME_KNOWN"].g0_outcome_true == ev[ev.kind == "OUTCOME_KNOWN"].outcome).all()
    # one REQUEST_ISSUED and one OUTCOME_KNOWN per request, with the request's outcome
    for kind in ("REQUEST_ISSUED", "OUTCOME_KNOWN"):
        assert sorted(ev[ev.kind == kind].request_id) == list(range(len(pairs)))
    known = ev[ev.kind == "OUTCOME_KNOWN"].set_index("request_id")
    assert (known.outcome.loc[df.rid].to_numpy() == df.outcome.to_numpy()).all()
    assert set(known.outcome) <= OUTCOMES and known.loc[8, "outcome"] == "NO_ROUTE"
    issued = ev[ev.kind == "REQUEST_ISSUED"].set_index("request_id")
    assert (known.latency_ps == known.t_ps - issued.t_ps.loc[known.index]).all()
    assert issued.loc[0, ["src", "dst", "route", "node", "peer"]].tolist() == ["n0", "n4", "0-1-2-3-4", "n0", "n4"]
    heralds = ev[ev.kind == "EG_HERALD"]
    assert (heralds.n_attempts >= 1).all() and (heralds.peer.notna()).all()
    # EG_HERALD: one row per heralded pair, as counted by the controller while the request is open
    if signalling == "omniscient":
        assert len(heralds) == df.eg_success.sum()


def test_g0_keys_only_carry_ground_truth():
    """Observable keys hold what the network reports; the truth (natural coin, decision, true state) only under
    g0_*. An attacker that measures in the wrong basis and reports success looks like an honest swap."""
    pol = {2: dict(variant="operation", report_success=True, targets=frozenset({"n0"}), seed=1)}
    ctrl, df, ev = run(nx.path_graph(5), PAIRS, HardwareProfile(), policies=pol, record_events=True)
    observable = [k for k in CONTRACT_KEYS if not k.startswith("g0_")]
    swaps = ev[ev.kind == "SWAP"]
    lying, honest = swaps[swaps.g0_executed == True], swaps[swaps.g0_executed == False]  # noqa: E712
    assert len(lying) > 0 and len(honest) > 0
    assert (lying.g0_stage == "wrong_basis_measurement").all() and (lying.g0_decided == True).all()  # noqa: E712
    # the observable part of a lying swap is shaped exactly like an honest one: reported success, 2 bits
    patterns = []
    for part in (lying, honest):
        assert (part.reported_success == True).all() and part.meas_bits.str.fullmatch("[01]{2}").all()  # noqa: E712
        patterns.append({tuple(r) for r in part[observable].notna().to_numpy()})
    assert patterns[0] == patterns[1] and len(patterns[0]) == 1
    # true state of deliveries: g0_correlators follow qra.monitoring.detectors.correlators of the stats
    dels = ev[ev.kind == "DELIVERY"].set_index("request_id")
    stats = df.set_index("rid").loc[dels.index]
    for rid, row in dels.iterrows():
        s = stats.loc[rid]
        expected = correlators(s.del_F_phi_plus, s.del_F_phi_minus, s.del_F_psi_plus, s.del_F_psi_minus)
        assert [float(x) for x in row.g0_correlators.split(",")] == [float(x) for x in expected]
        assert row.g0_f_phi_plus == s.del_F_phi_plus and row.g0_concurrence == s.del_concurrence
        assert row.label_fidelity == s.del_label_fidelity
    # the heuristic label (observable) is not the true fidelity of an attacked delivery
    attacked = set(lying.request_id)
    bad = dels.loc[dels.index.isin(attacked)]
    assert len(bad) > 0 and (bad.g0_f_phi_plus <= 0.5 + 1e-9).all() and (bad.label_fidelity > 0.9).all()


# ---------------------------------------------------------------------------------------------
# Causal signalling
# ---------------------------------------------------------------------------------------------
def outcome_times_check(results: list[dict], ev: pd.DataFrame, g, hw, causal: bool, budget: int = 2) -> set:
    """OUTCOME_KNOWN = physical event + exact delay (0 when omniscient); teardown at t_known + d(src, node);
    swap results reach a node no earlier than the propagation delay from the swapping node."""
    delay = (lambda a, b: d_ps(g, a, b, hw)) if causal else (lambda a, b: 0)
    seen = set()
    for s in results:
        if s["outcome"] == "NO_ROUTE":
            continue
        rid, src = s["rid"], s["src"]
        e = ev[ev.request_id == rid]
        known = e[e.kind == "OUTCOME_KNOWN"]
        assert len(known) == 1
        tk = int(known.t_ps.iloc[0])
        assert tk == s["t_done"]
        if causal:
            assert tk == s["t_outcome_known_ps"]
        if not s["approved"]:      # RSVP answer reaches the source by message (or the window closes locally)
            rsvp = e[e.kind == "RSVP_RESULT"]
            assert s["outcome"] == "REJECTED" and tk == (rsvp.t_ps.iloc[0] if len(rsvp) else s["t_end"] + 1)
            assert not (e.kind == "TEARDOWN").any()
            seen.add("REJECTED")
            continue
        fails = e[(e.kind == "SWAP") & (e.reported_success == False)]  # noqa: E712
        news = sorted(int(t) + delay(idx(n), src) for t, n in zip(fails.t_ps, fails.node))
        dl = e[e.kind == "DELIVERY"]
        assert len(dl) <= 1
        # contract: both ends confirmed (DELIVERY, logged by the end confirming last) + d(dst, src)
        t_del_news = int(dl.t_ps.iloc[0]) + delay(s["dst"], src) if len(dl) else None
        out = s["outcome"]
        seen.add(out)
        if out == "SUCCESS":
            assert t_del_news == tk and sum(t < tk for t in news) < budget
            if causal:
                assert s["latency_known_ps"] == tk - s["t_start"] and s["latency_ps"] == dl.t_ps.iloc[0] - s["t_start"]
        elif out == "FAIL_SWAP":
            assert len(news) >= budget and news[budget - 1] == tk
            assert t_del_news is None or t_del_news >= tk
        elif out == "TIMEOUT":
            assert tk == s["t_end"] + 1 and sum(t < tk for t in news) < budget
            assert t_del_news is None or t_del_news >= tk
        else:
            raise AssertionError(out)
        # teardown: each path node exactly once, when the source's order reaches it
        td = e[e.kind == "TEARDOWN"]
        path = [int(v) for v in s["path"].split("-")]
        assert sorted(td.node) == sorted(node_name(v) for v in path)
        for n, t in zip(td.node, td.t_ps):
            assert t == tk + delay(src, idx(n)) and t >= tk
    # swap results reach the ends of the swapped pair after the propagation delay (correction never early)
    swaps = ev[ev.kind == "SWAP"]
    for row in ev[ev.kind == "SWAP_RESULT_RECEIVED"].itertuples():
        sent = swaps[(swaps.request_id == row.request_id) & (swaps.node == row.peer)]
        assert (sent.t_ps + d_ps(g, idx(row.peer), idx(row.node), hw) == row.t_ps).any()
    return seen


@pytest.mark.parametrize("causal", [False, True])
def test_outcome_known_after_exact_signalling_delay(causal):
    g = nx.path_graph(5)
    pol = {2: dict(variant="control", control_mode="drop", intensity=0.3, targets=frozenset({"n0"}), seed=5),
           3: dict(variant="abort", targets=frozenset({"n0"}), intensity=0.3, seed=6)}
    ctrl, df, ev = run(g, PAIRS * 2, policies=pol, signalling="causal" if causal else "omniscient",
                       record_events=True)
    seen = outcome_times_check(ctrl.results(), ev, g, HW, causal)
    assert {"SUCCESS", "FAIL_SWAP", "TIMEOUT"} <= seen
    if causal:
        # news really is late: some outcomes are known strictly after their physical event
        dels = ev[ev.kind == "DELIVERY"].set_index("request_id")
        known = ev[ev.kind == "OUTCOME_KNOWN"].set_index("request_id")
        ok = df[df.outcome == "SUCCESS"].rid
        assert (known.t_ps.loc[ok] > dels.t_ps.loc[ok]).any()


def test_delivery_news_travels_from_dst_even_when_the_source_confirms_last():
    """Contract: a delivery is known when both ends have confirmed + d(dst, src). When the source is the last
    end to confirm, its own confirmation does not tell it that dst holds the pair: the news still takes
    d(dst, src), so OUTCOME_KNOWN(SUCCESS) is never at the DELIVERY instant on a multi-hop path."""
    g = nx.path_graph(5)
    ctrl, df, ev = run(g, [(0, 4), (4, 0)] * 6, HardwareProfile(swap_success_prob=0.9), seed=4,
                       signalling="causal", record_events=True)
    dels = ev[ev.kind == "DELIVERY"].set_index("request_id")
    known = ev[ev.kind == "OUTCOME_KNOWN"].set_index("request_id")
    ok = df[df.outcome == "SUCCESS"].set_index("rid")
    assert (dels.node.loc[ok.index] == ok.src.map(node_name)).any()      # the source confirmed last at least once
    for rid, s in ok.iterrows():
        d = d_ps(g, s.dst, s.src, HW)
        assert known.t_ps.loc[rid] == dels.t_ps.loc[rid] + d > dels.t_ps.loc[rid]
        assert s.latency_known_ps == s.latency_ps + d


def test_true_outcome_differs_from_known_only_with_signalling_delay():
    """g0_outcome_true is the outcome judged at physical event times. With 20 km links the news of a delivery
    made just before the window closes arrives after the local timeout: known TIMEOUT, true SUCCESS."""
    g = nx.path_graph(5)
    hw = HardwareProfile(link_length_km=20, swap_success_prob=0.7, generation_model="fast")
    for signalling in ("omniscient", "causal"):
        ctrl, df, ev = run(g, [(0, 4), (4, 0)] * 5, hw, seed=2, window_ps=3 * 10**9, signalling=signalling,
                           record_events=True)
        known = ev[ev.kind == "OUTCOME_KNOWN"].set_index("request_id").sort_index()
        late = known[known.outcome != known.g0_outcome_true]
        if signalling == "omniscient":
            assert late.empty
            continue
        assert set(zip(late.outcome, late.g0_outcome_true)) == {("TIMEOUT", "SUCCESS")}
        dels = ev[ev.kind == "DELIVERY"].set_index("request_id")
        for rid in late.index:
            s = df.set_index("rid").loc[rid]
            t_news = dels.t_ps.loc[rid] + d_ps(g, s.dst, s.src, hw)
            assert dels.t_ps.loc[rid] <= s.t_end < t_news and known.t_ps.loc[rid] == s.t_end + 1
            assert s.delivered == 1 and s.latency_ps == dels.t_ps.loc[rid] - s.t_start
            assert pd.isna(s.latency_known_ps)
        outcome_times_check(ctrl.results(), ev, g, hw, causal=True)


def test_causal_teardown_is_not_instantaneous():
    """Audit F12/M6: the omniscient controller tears every path node down at once; the causal one cannot."""
    g = nx.path_graph(5)
    for signalling, spread in (("omniscient", 0), ("causal", d_ps(g, 0, 4, HW))):
        ctrl, df, ev = run(g, [(0, 4)] * 3, signalling=signalling, record_events=True)
        td = ev[ev.kind == "TEARDOWN"].groupby("request_id").t_ps
        assert ((td.max() - td.min()) == spread).all()


def test_causal_mode_is_deterministic_and_close_to_omniscient():
    g = nx.path_graph(3)
    hw = HardwareProfile(swap_success_prob=0.8)
    pol = {1: dict(variant="abort", targets=frozenset({"n0"}), intensity=0.5, seed=7)}
    pairs = [(0, 2), (2, 0)] * 50
    rates = {}
    for signalling in ("omniscient", "causal"):
        ctrl, df, ev = run(g, pairs, hw, seed=9, policies=pol, signalling=signalling, record_events=True)
        rates[signalling] = (df.outcome == "SUCCESS").to_numpy()
        if signalling == "causal":
            ctrl2, df2, _ = run(g, pairs, hw, seed=9, policies=pol, signalling=signalling, record_events=True)
            assert same_results(ctrl.results(), ctrl2.results()) and ctrl.event_log == ctrl2.event_log
    a, b = rates["omniscient"], rates["causal"]
    _, p = fisher_exact([[a.sum(), len(a) - a.sum()], [b.sum(), len(b) - b.sum()]])
    assert p > 0.01 and abs(a.mean() - b.mean()) < 0.15, (a.mean(), b.mean())
    assert 0.2 < b.mean() < 0.95      # the attack and natural failures both matter


# ---------------------------------------------------------------------------------------------
# Concurrent traffic
# ---------------------------------------------------------------------------------------------
def test_concurrent_poisson_traffic_on_a_grid():
    g = nx.convert_node_labels_to_integers(nx.grid_2d_graph(3, 3), ordering="sorted")
    rng = np.random.default_rng(5)
    n = 30
    pairs = []
    while len(pairs) < n:
        s, d = (int(x) for x in rng.choice(9, size=2, replace=False))
        pairs.append((s, d))
    times = [int(t) for t in 10**6 + np.cumsum(rng.exponential(2 * 10**8, size=n))]   # mean gap 0.2 ms
    window = 10**9
    hw = HardwareProfile(swap_success_prob=0.8)
    ctrl, df, ev = run(g, pairs, hw, issue_times_ps=times, window_ps=window, signalling="causal",
                       record_events=True)
    assert len(df) == n and set(df.outcome) <= OUTCOMES and df.outcome.notna().all()
    assert (df.t_issue.to_numpy() == np.array(times)).all() and (df.t_end - df.t_start == window).all()
    hop_ps = int(hw.link_length_km * 1e3 / SPEED_OF_LIGHT)
    assert (df.t_start - df.t_issue == 3 * df.hops * hop_ps + 10**6).all()     # own RSVP setup per request
    starts, ends = df.t_start.to_numpy(), df.t_end.to_numpy()
    assert (starts[1:] < ends[:-1]).sum() >= n // 2                                 # windows overlap
    assert (np.diff(ev.t_ps.to_numpy()) >= 0).all()
    counts = df.outcome.value_counts()
    assert counts.get("SUCCESS", 0) > 0 and counts.get("REJECTED", 0) > 0          # served and conflicting
    # every delivery is attributed to a request between the delivering ends
    for row in ev[ev.kind == "DELIVERY"].itertuples():
        s = df.set_index("rid").loc[row.request_id]
        assert {idx(row.node), idx(row.peer)} == {s.src, s.dst}
    outcome_times_check(ctrl.results(), ev, g, hw, causal=True)


def test_concurrent_conflicts_are_rejected_without_crashing():
    """Two memories per router: node 1 serves one request at a time, an overlapping request through it is
    REJECTED, and a concurrent request on a disjoint segment is served."""
    hw = HardwareProfile(memo_size=2)
    g = nx.path_graph(4)
    pairs = [(0, 2), (2, 0), (2, 3)]
    times = [10**6, 10**6 + 1000, 10**6 + 5 * 10**7]
    for signalling in ("omniscient", "causal"):
        ctrl, df, ev = run(g, pairs, hw, issue_times_ps=times, signalling=signalling, record_events=True)
        assert df.outcome.tolist() == ["SUCCESS", "REJECTED", "SUCCESS"]
        assert df.t_start.iloc[2] < df.t_end.iloc[0]                              # served concurrently
        rsvp = ev[ev.kind == "RSVP_RESULT"].set_index("request_id").sort_index()
        assert rsvp.approved.tolist() == [True, False, True]
        outcome_times_check(ctrl.results(), ev, g, hw, causal=signalling == "causal")
    # later traffic on the freed memories is served
    _, df2, _ = run(g, pairs + [(2, 0)], hw, issue_times_ps=times + [times[-1] + 3 * 10**9])
    assert df2.outcome.iloc[-1] == "SUCCESS"


def test_issue_times_validation():
    g = nx.path_graph(3)
    with pytest.raises(ValueError, match="reseed_modulo"):
        run_sequence(RunSpec(g, HW, [(0, 2)] * 2, seed=1, issue_times_ps=[10**6, 2 * 10**6], reseed_modulo=2))
    with pytest.raises(ValueError, match="instants"):
        run_sequence(RunSpec(g, HW, [(0, 2)] * 2, seed=1, issue_times_ps=[10**6]))
    with pytest.raises(ValueError, match="signalling"):
        run_sequence(RunSpec(g, HW, [(0, 2)], seed=1, signalling="instant"))
    with pytest.raises(ValueError, match="alternatives"):
        run_sequence(RunSpec(g, HW, [(0, 2)] * 2, seed=1, attack_start_ps=10**6, attack_from_request=1))


# ---------------------------------------------------------------------------------------------
# Attack epoch
# ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("signalling", ["omniscient", "causal"])
def test_actions_only_inside_the_attack_epoch(signalling):
    g = nx.path_graph(3)
    pol = {1: dict(variant="abort", targeted=False, seed=1)}     # every swap at n1 is attacked when consulted
    slot = 2 * 10**9
    t_on, t_off = 10**6 + 3 * slot + 5 * 10**8, 10**6 + 8 * slot + 3 * 10**7
    ctrl, df, ev = run(g, [(0, 2)] * 12, HardwareProfile(), policies=pol, slot_ps=slot, signalling=signalling,
                       attack_start_ps=t_on, attack_end_ps=t_off, record_events=True)
    swaps = ev[ev.kind == "SWAP"]
    inside = (swaps.t_ps >= t_on) & (swaps.t_ps < t_off)
    assert inside.any() and (~inside).any()
    assert (swaps.g0_executed == inside).all() and (swaps.g0_decided == inside).all()
    log = pd.DataFrame(ctrl.tl.qra_ctx.policies["n1"].log)
    assert ((log.t_ps >= t_on) & (log.t_ps < t_off)).all()
    attacked = df[(df.t_issue >= 10**6 + 4 * slot) & (df.t_end < t_off)]
    assert len(attacked) > 0 and (attacked.outcome == "FAIL_SWAP").all()
    assert (df[df.t_end < t_on].outcome == "SUCCESS").all() and (df[df.t_issue >= t_off].outcome == "SUCCESS").all()


def test_attack_end_combines_with_attack_from_request():
    g = nx.path_graph(3)
    pol = {1: dict(variant="abort", targeted=False, seed=1)}
    slot = 2 * 10**9
    t_off = 10**6 + 6 * slot
    ctrl, df, ev = run(g, [(0, 2)] * 9, HardwareProfile(), policies=pol, slot_ps=slot, attack_from_request=3,
                       attack_end_ps=t_off, record_events=True)
    assert df.outcome.tolist() == ["SUCCESS"] * 3 + ["FAIL_SWAP"] * 3 + ["SUCCESS"] * 3
    executed = ev[(ev.kind == "SWAP") & (ev.g0_executed == True)]  # noqa: E712
    assert (executed.t_ps >= df.t_issue.iloc[3]).all() and (executed.t_ps < t_off).all()
