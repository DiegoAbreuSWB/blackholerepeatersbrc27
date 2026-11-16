"""Hop-count shortest-path routing with hop-by-hop consistent forwarding tables.

For each destination d a BFS tree rooted at d is built (neighbours visited in sorted order, so ties
are broken deterministically). The next hop of node u towards d is u's parent in that tree, hence
following next hops from any source reproduces exactly ``route(src, d)``, a minimum-hop path.
The same routes are used by every modelling level (A, B, C) so comparisons are paired.
"""
from __future__ import annotations

from collections import deque


class HopRouting:
    def __init__(self, graph):
        self.graph = graph
        self._parent: dict = {}

    def _tree(self, dst):
        if dst not in self._parent:
            parent = {dst: None}
            q = deque([dst])
            while q:
                u = q.popleft()
                for v in sorted(self.graph.neighbors(u)):
                    if v not in parent:
                        parent[v] = u
                        q.append(v)
            self._parent[dst] = parent
        return self._parent[dst]

    def next_hop(self, src, dst):
        p = self._tree(dst)
        return p.get(src) if src in p and src != dst else None

    def route(self, src, dst):
        p = self._tree(dst)
        if src not in p:
            return None
        path = [src]
        while path[-1] != dst:
            path.append(p[path[-1]])
        return path

    def forwarding_table(self, src) -> dict:
        table = {}
        for dst in self.graph.nodes:
            if dst != src:
                nh = self.next_hop(src, dst)
                if nh is not None:
                    table[dst] = nh
        return table
