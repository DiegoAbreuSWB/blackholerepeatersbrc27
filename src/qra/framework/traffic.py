"""Traffic generation for IDS campaigns: request issue times and (source, destination) pairs.

All functions are pure given their ``numpy.random.Generator``: the same seed gives the same traffic.
Concurrent (Poisson) traffic is meant for ``RunSpec(issue_times_ps=...)``; the ``sequential`` model keeps
the legacy slot-by-slot issue (``issue_times_ps=None``). Campaign runners draw pairs with :func:`pairs`, which
lets attacker nodes issue requests like any other node: excluding them as sources (the legacy model) would
make "the only node that never issues a request" an exact attacker locator in the exported G1 ``src_uid``.
"""
from __future__ import annotations

import numpy as np

PS_PER_S = 10**12


def _node_list(graph) -> list:
    try:
        return sorted(graph.nodes)
    except TypeError:
        return list(graph.nodes)


def poisson_issue_times(n: int, rate_per_s: float, rng: np.random.Generator, t0_ps: int = 0) -> list[int]:
    """``n`` arrival instants (ps) of a Poisson process of rate ``rate_per_s`` started at ``t0_ps``.

    Inter-arrival times are i.i.d. exponential with mean ``1e12 / rate_per_s`` ps; arrival instants are
    rounded to the nearest ps after the cumulative sum, so they are non-decreasing ints (> ``t0_ps`` except
    for a sub-ps first gap).
    """
    if n < 0 or rate_per_s <= 0:
        raise ValueError(f"need n >= 0 and rate_per_s > 0, got n={n}, rate_per_s={rate_per_s}")
    if n == 0:
        return []
    gaps = rng.exponential(PS_PER_S / rate_per_s, size=n)
    return [int(t) for t in np.rint(int(t0_ps) + np.cumsum(gaps)).astype(np.int64)]


def sample_pairs(graph, n: int, rng: np.random.Generator, exclude_src=()) -> list[tuple]:
    """``n`` (src, dst) pairs: src uniform over nodes not in ``exclude_src``, dst uniform over the others.

    Drawn without rejection: two integer draws per request. ``exclude_src=attackers`` reproduces
    ``level_a.sample_pairs_original`` (Alice among honest nodes, Bob among all other nodes), but must not be
    used for exported datasets: the attackers are then the only nodes with no ``REQUEST_ISSUED`` source,
    which localizes them. Use :func:`pairs` there.
    """
    nodes = _node_list(graph)
    excl = set(exclude_src)
    allowed = [v for v in nodes if v not in excl]
    if not allowed or len(nodes) < 2:
        raise ValueError("no admissible source node (or fewer than two nodes)")
    pos = {v: i for i, v in enumerate(nodes)}
    pairs = []
    for _ in range(n):
        a = allowed[int(rng.integers(len(allowed)))]
        j = int(rng.integers(len(nodes) - 1))       # index among the nodes other than a
        pairs.append((a, nodes[j + (j >= pos[a])]))
    return pairs


def issue_times(traffic: dict, rng: np.random.Generator, t0_ps: int = 0) -> list[int] | None:
    """Issue instants for a resolved ``traffic`` block: Poisson list, or ``None`` for the legacy sequential
    issue (``RunSpec`` spaces requests by ``slot_ps``; a runner can use ``1e12 / rate_per_s`` as slot)."""
    if traffic["model"] == "poisson":
        return poisson_issue_times(traffic["n_requests"], traffic["rate_per_s"], rng, t0_ps)
    if traffic["model"] == "sequential":
        return None
    raise ValueError(f"unknown traffic model {traffic['model']!r}")


def pairs(traffic: dict, graph, rng: np.random.Generator, target=None, dest_sets: dict | None = None
          ) -> list[tuple]:
    """(src, dst) pairs for a resolved ``traffic`` block. ``uniform``: ``n_requests`` pairs with src uniform over
    **all** nodes (attackers included, so that the source counts carry no attacker information) and dst
    uniform over the other nodes. ``hot_target``: each request comes from ``target`` with probability
    ``target_share`` (exposure control of the benchmark; the same in the paired clean and benign scenarios),
    otherwise from a node drawn uniformly among the others. ``dest_sets``: {source: allowed destinations} (the
    controlled ``r1r2`` case); other sources draw destinations uniformly."""
    dist = traffic["pair_distribution"]
    if dist == "uniform" and not dest_sets:
        return sample_pairs(graph, traffic["n_requests"], rng)
    if dist not in ("uniform", "hot_target"):
        raise ValueError(f"unknown pair distribution {dist!r}")
    if dist == "hot_target" and target is None:
        raise ValueError("pair distribution hot_target needs the target node")
    nodes = _node_list(graph)
    share = float(traffic.get("target_share", 0.0)) if dist == "hot_target" else None
    others = [v for v in nodes if v != target] if dist == "hot_target" else nodes
    out = []
    for _ in range(int(traffic["n_requests"])):
        if dist == "hot_target" and rng.random() < share:
            a = target
        else:
            a = others[int(rng.integers(len(others)))]
        allowed = list(dest_sets[a]) if dest_sets and a in dest_sets else [v for v in nodes if v != a]
        out.append((a, allowed[int(rng.integers(len(allowed)))]))
    return out
