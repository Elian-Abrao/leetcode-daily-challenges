from __future__ import annotations

from typing import List


class Solution:
    def maxNumEdgesToRemove(self, n: int, edges: List[List[int]]) -> int:
        # Disjoint Set Union with path compression (iterative) and union by
        # attaching one root under another. We track component count so we can
        # cheaply verify full connectivity at the end.
        class DSU:
            __slots__ = ("parent", "components")

            def __init__(self, n: int) -> None:
                # 1-indexed nodes; node 0 is unused but harmless.
                self.parent = list(range(n + 1))
                self.components = n

            def find(self, x: int) -> int:
                # Path halving keeps amortized cost near O(alpha(n)).
                while self.parent[x] != x:
                    self.parent[x] = self.parent[self.parent[x]]
                    x = self.parent[x]
                return x

            def union(self, a: int, b: int) -> bool:
                ra, rb = self.find(a), self.find(b)
                if ra == rb:
                    # Already connected: this edge would create a cycle.
                    return False
                self.parent[ra] = rb
                self.components -= 1
                return True

        alice = DSU(n)
        bob = DSU(n)
        used = 0

        # Greedy: type 3 edges are the most valuable since they help BOTH
        # players. Process them first and only keep those that merge distinct
        # components (any cycle-closing type 3 edge is always safe to remove).
        for t, u, v in edges:
            if t == 3 and alice.union(u, v):
                # Both UFs started identical, so a successful merge in alice
                # is guaranteed successful in bob too.
                bob.union(u, v)
                used += 1

        # Type 1 edges help only Alice; keep them only when they merge two
        # of her components.
        for t, u, v in edges:
            if t == 1 and alice.union(u, v):
                used += 1

        # Type 2 edges help only Bob; same logic.
        for t, u, v in edges:
            if t == 2 and bob.union(u, v):
                used += 1

        # Full traversal requires each player's graph to be a single component.
        if alice.components != 1 or bob.components != 1:
            return -1

        # Every remaining edge (total - used) is removable without breaking
        # connectivity for either player.
        return len(edges) - used