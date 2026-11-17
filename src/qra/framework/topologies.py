"""Topologies and route sets of the IDS benchmark (docs/benchmark/00_protocol.md).

``r1r2``: controlled ambiguity case. The target source S (node 0) reaches its destinations D = {3, 4, 5, 6} only
through R1 (node 1) and R2 (node 2) on every hop-count shortest route, so a source-selective attacker at R1 and one
at R2 expose exactly the same requests under shortest-path routing. Two longer routes break the tie:

* S-R1-X1-X2-H (nodes 0-1-7-8-3) passes R1 and avoids R2;
* S-Y1-Y2-R2-H (nodes 0-9-10-2-3) passes R2 and avoids R1.

H (node 3) is interior to S's routes towards 4, 5, 6 but is the destination of S -> 3, so it is separable from R1
and R2. Other sources (all nodes but S draw destinations uniformly) give each candidate its own background
routes.

``diverse_routes``: a route policy that, for a fraction of requests, uses an alternative simple path of at most
``max_stretch`` extra hops (uniform among the alternatives), through the normal reservation interface
(``RunSpec.routes``).
"""
from __future__ import annotations

import itertools

import networkx as nx
import numpy as np

R1R2_SOURCE, R1R2_R1, R1R2_R2, R1R2_HUB = 0, 1, 2, 3
R1R2_DESTINATIONS = (3, 4, 5, 6)
R1R2_EDGES = ((0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (3, 6), (4, 5), (5, 6),
              (1, 7), (7, 8), (8, 3),            # R1 -> H avoiding R2
              (0, 9), (9, 10), (10, 2),          # S -> R2 avoiding R1
              (11, 9), (11, 7))                  # a west node feeding both bypasses (background traffic)


def r1r2_graph() -> nx.Graph:
    g = nx.Graph()
    g.add_nodes_from(range(12))
    g.add_edges_from(R1R2_EDGES)
    return g


def make_bench_graph(family: str, n: int, param, seed: int) -> nx.Graph:
    """``r1r2`` (fixed, ``n`` must be 12) or the families of ``replication.make_graph``."""
    if family == "r1r2":
        if n != 12:
            raise ValueError(f"r1r2 has 12 nodes, got n={n}")
        return r1r2_graph()
    from ..experiments.replication import make_graph
    return make_graph(family, n, param, seed)


def alternative_paths(graph, src, dst, max_stretch: int, shortest: list) -> list[list]:
    """Simple paths from ``src`` to ``dst`` with at most ``max_stretch`` more hops than ``shortest``, excluding it,
    in a deterministic order (length, then node sequence)."""
    limit = len(shortest) - 1 + int(max_stretch)
    out = []
    for p in nx.shortest_simple_paths(graph, src, dst):
        if len(p) - 1 > limit:
            break
        if p != shortest:
            out.append(list(p))
    return sorted(out, key=lambda p: (len(p), p))


def diverse_routes(graph, pairs: list, frac: float, max_stretch: int, rng: np.random.Generator) -> list:
    """Explicit routes (``RunSpec.routes``): with probability ``frac`` a request uses an alternative path (uniform
    among :func:`alternative_paths`), otherwise ``None`` (hop-count route). One uniform draw per request and one
    integer draw per diverted request, so the traffic stream is untouched."""
    from ..routing.hops import HopRouting
    routing = HopRouting(graph)
    cache: dict = {}
    routes = []
    for s, d in pairs:
        if rng.random() >= frac:
            routes.append(None)
            continue
        key = (s, d)
        if key not in cache:
            sp = routing.route(s, d)
            cache[key] = alternative_paths(graph, s, d, max_stretch, sp) if sp is not None else []
        alts = cache[key]
        routes.append(alts[int(rng.integers(len(alts)))] if alts else None)
    return routes


def destinations_via(graph, source, node) -> tuple:
    """Destinations d whose hop-count route (``qra.routing.hops.HopRouting``) from ``source`` has ``node`` as an
    interior node (sorted)."""
    from ..routing.hops import HopRouting
    routing = HopRouting(graph)
    out = []
    for d in sorted(graph.nodes()):
        if d == source:
            continue
        r = routing.route(source, d)
        if r and node in r[1:-1]:
            out.append(d)
    return tuple(out)


def interior_nodes(route) -> list:
    return list(route[1:-1]) if route is not None and len(route) > 2 else []


def separating_routes(graph, src, destinations, a, b, max_stretch: int) -> dict:
    """For a source and two candidate nodes, the alternative routes (stretch <= ``max_stretch``) towards
    ``destinations`` that contain exactly one of them as interior node: {"a_only": [...], "b_only": [...]}."""
    from ..routing.hops import HopRouting
    routing = HopRouting(graph)
    out = {"a_only": [], "b_only": []}
    for d in destinations:
        sp = routing.route(src, d)
        if sp is None:
            continue
        for p in itertools.chain([sp], alternative_paths(graph, src, d, max_stretch, sp)):
            inner = set(interior_nodes(p))
            if a in inner and b not in inner:
                out["a_only"].append(p)
            elif b in inner and a not in inner:
                out["b_only"].append(p)
    return out
