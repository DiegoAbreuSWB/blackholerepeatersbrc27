"""Benchmark forward model and inverse inference (docs/benchmark/00_protocol.md §5).

* forward model: Pauli eigenvalues compose multiplicatively through a swap (exact density matrices, independent
  oracle ``qra.quantum.oracle``), and the attack / benign channels have the eigenvalues the model assumes;
* inverse: recovery of the right component in an identifiable case; exact equivalence (identical GLR) and
  abstention when two candidates always co-occur; separation once a route through only one of them exists;
* missing pairs: a request without a measured pair contributes no parity; a candidate without evidence has GLR 0;
* causality: scores at an instant never change when later observations are added;
* label isolation: detectors receive only :class:`Observations` (no G0 field).
"""
from __future__ import annotations

import dataclasses

import numpy as np
import pandas as pd
import pytest

from qra.benchmark import forward as fw
from qra.benchmark import inference as inf
from qra.benchmark.data import BASIS_SIGN, PS, Observations
from qra.benchmark.detectors import METHOD_VIEW, ScenarioEngine
from qra.quantum import bell, oracle

PAULI = {"I": np.eye(2), "X": np.array([[0, 1], [1, 0]]), "Y": np.array([[0, -1j], [1j, 0]]),
         "Z": np.diag([1, -1])}


def _pauli_pair(probs) -> np.ndarray:
    """(I x E)(|Phi+><Phi+|) for a Pauli channel E with probabilities (pI, pX, pY, pZ)."""
    phi = bell.bell_dm("phi+")
    out = np.zeros((4, 4), complex)
    for p, k in zip(probs, "IXYZ"):
        U = np.kron(np.eye(2), PAULI[k])
        out += p * U @ phi @ U.conj().T
    return out


def _correlators(rho) -> np.ndarray:
    return np.array([np.real(np.trace(rho @ np.kron(PAULI[k], PAULI[k]))) for k in "XYZ"])


@pytest.mark.parametrize("seed", range(5))
def test_pauli_eigenvalues_multiply_through_a_swap(seed):
    rng = np.random.default_rng(seed)
    p1, p2 = rng.dirichlet(np.ones(4)), rng.dirichlet(np.ones(4))
    out = oracle.noisy_swap_average(_pauli_pair(p1), _pauli_pair(p2))     # BSM + Pauli correction, averaged
    lam = fw.route_eigenvalues([fw.pauli_eigenvalues(p1), fw.pauli_eigenvalues(p2)])
    corr = _correlators(out)
    assert np.allclose(corr, [lam[0], -lam[1], lam[2]], atol=1e-10)


def test_depolarizing_before_bsm_gives_lambda_one_minus_p():
    p = 0.37
    out = oracle.noisy_swap_average(bell.bell_dm("phi+"), bell.bell_dm("phi+"), gate_fid=1 - p)
    assert np.allclose(_correlators(out), [1 - p, -(1 - p), 1 - p], atol=1e-10)


def test_wrong_basis_measurement_gives_zero_eigenvalues_on_average():
    """Z(x)Z measurement on the inner qubits instead of the BSM (QBHA operation variant): averaged over outcomes
    and corrections the end pair has <XX> = <YY> = 0 (and a ZZ whose sign depends on the outcome)."""
    rho = oracle.initial_state(bell.bell_dm("phi+"), bell.bell_dm("phi+"))
    corrs = []
    for a in (0, 1):
        for b in (0, 1):
            P = bell.op_on(np.kron(np.diag([1 - a, a]), np.diag([1 - b, b])), [1, 2], 4)
            branch = P @ rho @ P.conj().T
            pr = np.real(np.trace(branch))
            ab = bell.partial_trace_keep(branch / pr, [0, 3], 4)
            C = oracle.correction_for(a, b)
            ab = np.kron(np.eye(2), C) @ ab @ np.kron(np.eye(2), C).conj().T
            corrs.append(pr * _correlators(ab))
    avg = np.sum(corrs, axis=0)
    assert np.allclose(avg[:2], 0, atol=1e-12)


# ---------------------------------------------------------------------------------------------
# Synthetic observations
# ---------------------------------------------------------------------------------------------
def _obs(requests: list[dict], parities: list[dict], reports: list[dict] | None = None) -> Observations:
    rq = pd.DataFrame(requests)
    rq["interior"] = [r[1:-1] for r in rq.route]
    rq["hops"] = [len(r) - 1 for r in rq.route]
    par = pd.DataFrame(parities)
    if len(par):
        par["sign"] = par.basis.map(BASIS_SIGN)
        par["agree"] = (par.parity == par.sign).astype("int64")
        par["t_measured"] = par.t_avail
        par = par.merge(rq[["request_id", "src", "dst", "route", "interior", "hops"]], on="request_id")
    else:
        par = pd.DataFrame(columns=["request_id", "basis", "parity", "t_avail", "sign", "agree", "t_measured", "src",
                                    "dst", "route", "interior", "hops"])
    rep = pd.DataFrame(reports or [], columns=["request_id", "node", "ok", "t_avail", "src"])
    t_end = int(max(rq.t_out.max(), rq.t_issue_avail.max()))
    return Observations("syn", "joint_full", rq, rep, par, t_end)


def _synthetic(routes_by_src: dict, bad: tuple | None, n_per_route: int = 60, seed: int = 0, kappa: float = 0.0):
    """Ideal network (lambda = 1); requests on the given routes, interleaved in time; pairs measured in a random
    basis. Under ``bad`` = (v, s), pairs from s through interior v issued in the second half of the run have lambda
    ``kappa`` (the first half is the clean reference period, as in operation)."""
    rng = np.random.default_rng(seed)
    reqs, pars = [], []
    rid = 0
    order = [(s, route) for s, routes in routes_by_src.items() for route in routes] * n_per_route
    n_total = len(order)
    for s, route in order:
        if True:
            if True:
                t = int(rid * 0.1 * PS) + 1
                reqs.append(dict(request_id=rid, src=s, dst=route[-1], route=tuple(route), t_issue=t, t_issue_avail=t,
                                 outcome="SUCCESS", t_out=float(t + 1), measured=True))
                attacked = bad is not None and s == bad[1] and bad[0] in route[1:-1] and rid >= n_total // 2
                lam = kappa if attacked else 1.0
                b = ("XX", "YY", "ZZ")[int(rng.integers(3))]
                agree = rng.random() < (1 + lam) / 2
                parity = BASIS_SIGN[b] if agree else -BASIS_SIGN[b]
                pars.append(dict(request_id=rid, basis=b, parity=parity, t_avail=t + 2))
                rid += 1
    return _obs(reqs, pars)


def _glr_at_end(obs):
    """GLR at the end over a window covering the attacked second half (reference = the clean first half)."""
    eng = ScenarioEngine(obs, window_ps=obs.t_end // 2, step_ps=obs.t_end)
    st = eng.glr_state()
    return eng, st.glr["glr_quantum"][-1]


def test_identifiable_case_is_recovered():
    routes = {"S": [("S", "A", "B", "D"), ("S", "A", "C", "D")], "T": [("T", "B", "D2"), ("T", "C", "D2")]}
    obs = _synthetic(routes, bad=("B", "S"))
    eng, g = _glr_at_end(obs)
    loc = inf.localize(g, eng.cands, threshold=10.0)
    assert not loc.abstain and loc.top_node == "B"
    assert eng.cands.keys[int(np.argmax(g))] == ("sel", "B", "S")
    sel, src = eng.selectivity("glr_quantum", obs.t_end, "B")
    assert src == "S" and sel > inf.CHI2_1_95


def test_always_cooccurring_candidates_are_equivalent_and_abstain():
    """R1 and R2 are both interior to every route of the target S: identical membership => identical GLR (exact
    non-identifiability), the localizer returns both as suspects and abstains from a single answer."""
    routes = {"S": [("S", "R1", "R2", "H"), ("S", "R1", "R2", "H", "D")], "W": [("W", "R2", "H")]}
    obs = _synthetic(routes, bad=("R1", "S"))
    eng, g = _glr_at_end(obs)
    idx = eng.cands.index()
    assert g[idx[("sel", "R1", "S")]] == pytest.approx(g[idx[("sel", "R2", "S")]], abs=1e-12)
    classes = inf.equivalence_classes(eng.memb["parity"], eng.cands)
    assert any({("sel", "R1", "S"), ("sel", "R2", "S")} <= set(c) for c in classes)
    loc = inf.localize(g, eng.cands, threshold=10.0)
    assert loc.abstain and loc.reason == "tie" and set(loc.suspects[:2]) == {"R1", "R2"}


def test_a_route_through_only_one_candidate_resolves_the_ambiguity():
    routes = {"S": [("S", "R1", "R2", "H"), ("S", "R1", "X", "H"), ("S", "Y", "R2", "H")], "W": [("W", "R2", "H")]}
    obs = _synthetic(routes, bad=("R1", "S"))
    eng, g = _glr_at_end(obs)
    loc = inf.localize(g, eng.cands, threshold=10.0)
    assert not loc.abstain and loc.top_node == "R1"
    assert inf.incidence_rank([("S", "R1", "R2", "H")] * 3, ["R1", "R2"]) == 1
    assert inf.incidence_rank(routes["S"], ["R1", "R2"]) == 2


def test_missing_pairs_give_no_parity_evidence():
    routes = {"S": [("S", "A", "B", "D")]}
    obs = _synthetic(routes, bad=None)
    no_pairs = dataclasses.replace(obs, parities=obs.parities.iloc[0:0])
    eng = ScenarioEngine(no_pairs, window_ps=obs.t_end + PS, step_ps=obs.t_end)
    assert np.all(eng.glr_state().glr["glr_quantum"] == 0)
    assert np.all(eng.series("parity_cusum_src") == 0)


def test_scores_never_depend_on_future_observations():
    routes = {"S": [("S", "A", "B", "D"), ("S", "A", "C", "D")], "T": [("T", "B", "D2")]}
    full = _synthetic(routes, bad=("B", "S"), n_per_route=40, seed=3)
    cut = int(full.t_end * 0.6)
    past = full.until(cut)
    e_full = ScenarioEngine(full, window_ps=5 * PS, step_ps=PS)
    e_past = ScenarioEngine(dataclasses.replace(past, t_end=full.t_end), window_ps=5 * PS, step_ps=PS)
    k = e_full.times <= cut
    for m in METHOD_VIEW:
        a, b = e_full.series(m)[k], e_past.series(m)[k]
        assert np.allclose(a, b), m


def test_detectors_receive_no_ground_truth():
    fields = {f.name for f in dataclasses.fields(Observations)}
    assert fields == {"scenario_id", "view", "requests", "reports", "parities", "t_end", "meta"}
    obs = _synthetic({"S": [("S", "A", "D")]}, bad=None)
    cols = set(obs.requests.columns) | set(obs.parities.columns) | set(obs.reports.columns)
    assert not any(c.startswith("g0_") or c in ("kind", "condition", "node_uid", "t_on", "is_attacker") for c in cols)


def _mixed(seed: int = 5) -> Observations:
    """Synthetic scenario with every evidence kind: failures, rejections, node reports and parities (random)."""
    rng = np.random.default_rng(seed)
    routes = [("S", "A", "B", "D"), ("S", "A", "C", "D"), ("T", "B", "D2"), ("T", "C", "A", "S")]
    reqs, pars, reps = [], [], []
    for rid in range(400):
        route = routes[int(rng.integers(len(routes)))]
        t = int(rid * 0.5 * PS) + int(rng.integers(PS // 10))
        outcome = rng.choice(["SUCCESS", "FAIL_SWAP", "TIMEOUT", "REJECTED"], p=[0.6, 0.2, 0.05, 0.15])
        late = rng.random() < 0.05
        reqs.append(dict(request_id=rid, src=route[0], dst=route[-1], route=route, t_issue=t, t_issue_avail=t + 10,
                         outcome=None if late else outcome, t_out=np.nan if late else float(t + int(3 * PS)),
                         measured=outcome == "SUCCESS"))
        if outcome != "REJECTED":
            for v in route[1:-1]:
                reps.append(dict(request_id=rid, node=v, ok=bool(outcome == "SUCCESS" or rng.random() < 0.5),
                                 t_avail=t + int(rng.integers(2 * PS)), src=route[0]))
        if outcome == "SUCCESS" and rng.random() < 0.7:
            b = ("XX", "YY", "ZZ")[int(rng.integers(3))]
            pars.append(dict(request_id=rid, basis=b, parity=int(rng.choice([-1, 1])), t_avail=t + int(4 * PS)))
    obs = _obs(reqs, pars, sorted(reps, key=lambda r: r["t_avail"]))
    par = obs.parities.sort_values("t_avail", kind="stable").reset_index(drop=True)
    return dataclasses.replace(obs, parities=par)


@pytest.mark.parametrize("window_s", [7, 30])
def test_vectorised_window_features_match_the_direct_computation(window_s):
    from qra.benchmark.detectors import window_features, window_features_reference
    eng = ScenarioEngine(_mixed(), window_ps=window_s * PS, step_ps=2 * PS)
    fast, ref = window_features(eng), window_features_reference(eng)
    assert list(fast.columns) == list(ref.columns)
    for c in ref.columns:
        assert np.allclose(fast[c].to_numpy(float), ref[c].to_numpy(float), rtol=1e-12, atol=1e-12), c


def test_window_features_never_depend_on_future_observations():
    from qra.benchmark.detectors import window_features
    full = _mixed(seed=8)
    cut = int(full.t_end * 0.5)
    e_full = ScenarioEngine(full, window_ps=20 * PS, step_ps=3 * PS)
    e_past = ScenarioEngine(dataclasses.replace(full.until(cut), t_end=full.t_end), window_ps=20 * PS, step_ps=3 * PS)
    a, b = window_features(e_full), window_features(e_past)
    k = a.t <= cut
    for c in a.columns:
        assert np.allclose(a.loc[k, c].to_numpy(float), b.loc[k, c].to_numpy(float)), c


@pytest.mark.parametrize("method", ["glr_quantum", "glr_endpoint", "glr_ctrl", "glr_joint_full", "route_anom",
                                    "node_report_rate"])
def test_interval_localization_on_the_trailing_window_equals_the_scan(method):
    eng = ScenarioEngine(_mixed(seed=11), window_ps=30 * PS, step_ps=5 * PS)
    for t in eng.times[5::7]:
        a = eng.localize(method, int(t), threshold=0.5)
        b = eng.localize_interval(method, int(t) - eng.W, int(t), threshold=0.5)
        assert (a.top_node, a.suspects, a.abstain, a.reason) == (b.top_node, b.suspects, b.abstain, b.reason)
        assert np.isclose(a.max_glr, b.max_glr) and a.components == b.components


def test_accumulated_localization_never_uses_later_observations():
    full = _mixed(seed=12)
    eng_full = ScenarioEngine(full, window_ps=20 * PS, step_ps=5 * PS)
    lo, t = int(eng_full.times[10]), int(eng_full.times[30])
    eng_past = ScenarioEngine(dataclasses.replace(full.until(t), t_end=full.t_end), window_ps=20 * PS, step_ps=5 * PS)
    for m in ("glr_joint_full", "glr_endpoint"):
        assert np.allclose(eng_full.glr_vector(m, lo, t), eng_past.glr_vector(m, lo, t))
