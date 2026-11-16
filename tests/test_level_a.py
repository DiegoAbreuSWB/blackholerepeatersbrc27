"""Level A re-implementations reproduce the closed-form behaviour of the audited original code."""
import networkx as nx
import numpy as np
import pytest

from qra.experiments.level_a import OriginalModel, sample_pairs_original, simulate_orig, simulate_swap


def _two_hop_success(attack, n=4000, seed=0):
    rng = np.random.default_rng(seed)
    g = nx.path_graph(3)
    wins = 0
    for _ in range(n):  # fresh model per request: initial EPRs at F = 1
        res = simulate_orig(g, [1], {1: 0}, [(0, 2)], rng, attack=attack)
        wins += res[0]["success"]
    return wins / n


def test_orig_two_hop_honest_matches_closed_form():
    p = 1 - (1 - 0.8**3) ** 2           # two attempts of a swap with p = 0.8 * 0.8 * 0.8
    assert _two_hop_success(False) == pytest.approx(p, abs=0.025)


def test_orig_two_hop_attacked_matches_closed_form():
    p = 1 - (1 - 0.8 * 0.4 * 0.8) ** 2   # attacker factor 0.4 replaces 0.8
    assert _two_hop_success(True) == pytest.approx(p, abs=0.025)


def test_orig_one_hop_always_succeeds_and_consumes_nothing():
    rng = np.random.default_rng(1)
    m = OriginalModel(nx.path_graph(2), [], {}, rng)
    before = len(m.eprs[(0, 1)])
    assert all(m.chain([0, 1]) == 1 for _ in range(20))
    assert len(m.eprs[(0, 1)]) == before and m.used_eprs == 0


def test_orig_pairs_never_start_at_attacker():
    g = nx.barabasi_albert_graph(40, 2, seed=3)
    pairs = sample_pairs_original(g, [0, 1, 2], 500, np.random.default_rng(2))
    assert all(a not in (0, 1, 2) and a != b for a, b in pairs)


def test_swap_semantics_closed_form():
    rng = np.random.default_rng(5)
    g = nx.path_graph(3)
    n = 20000
    ok_h = sum(r["success"] for r in simulate_swap(g, [1], {1: 0}, [(0, 2)] * n, rng, attack=False))
    ok_a = sum(r["success"] for r in simulate_swap(g, [1], {1: 0}, [(0, 2)] * n, rng, attack=True))
    assert ok_h / n == pytest.approx(1 - 0.2**2, abs=0.01)
    assert ok_a / n == pytest.approx(1 - 0.6**2, abs=0.01)


def test_swap_semantics_non_target_unaffected():
    rng1, rng2 = np.random.default_rng(9), np.random.default_rng(9)
    g = nx.path_graph(4)
    a = simulate_swap(g, [1, 2], {1: 3, 2: 3}, [(0, 3)] * 300, rng1, attack=True)
    b = simulate_swap(g, [1, 2], {1: 3, 2: 3}, [(0, 3)] * 300, rng2, attack=False)
    assert [x["success"] for x in a] == [x["success"] for x in b]
