from __future__ import annotations

class UnionFind:
    """Union-Find data structure with size tracking and union by rank."""
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.size = [1] * n  # size of component including the node

    def find(self, x: int) -> int:
        # Path compression for efficiency
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> None:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return
        # Attach smaller rank tree under larger rank tree
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1


class Solution:
    def hitBricks(self, grid: list[list[int]], hits: list[list[int]]) -> list[int]:
        m, n = len(grid), len(grid[0])
        # Create a copy of the grid that will represent the state after all hits
        final = [row[:] for row in grid]
        for r, c in hits:
            if final[r][c] == 1:
                final[r][c] = 0  # erase the brick if present

        # Union-find with an extra virtual node representing the top edge
        uf = UnionFind(m * n + 1)
        TOP = m * n  # index of the virtual top node

        def index(r: int, c: int) -> int:
            """Map 2D coordinates to 1D index."""
            return r * n + c

        def union_with_neighbors(r: int, c: int) -> None:
            """Union the brick at (r,c) with its four adjacent bricks and the top."""
            if final[r][c] != 1:
                return
            cur = index(r, c)
            # Direct connection to top
            if r == 0:
                uf.union(cur, TOP)
            # Four adjacent cells
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and final[nr][nc] == 1:
                    uf.union(cur, index(nr, nc))

        # Initial union of all bricks remaining after all hits
        for r in range(m):
            for c in range(n):
                if final[r][c] == 1:
                    union_with_neighbors(r, c)

        # Process hits in reverse order
        res = [0] * len(hits)
        for i in range(len(hits) - 1, -1, -1):
            r, c = hits[i]
            # If there was no brick originally, no change happens
            if grid[r][c] == 0:
                continue

            # Size of the TOP component before adding the brick back
            prev = uf.size[uf.find(TOP)]

            # Add the brick back and reconnect it
            final[r][c] = 1
            union_with_neighbors(r, c)

            # New size after the addition
            cur = uf.size[uf.find(TOP)]
            # The brick itself is counted in the new size but not in the old.
            # Any additional increase beyond that comes from bricks that
            # become reconnected and would have fallen when this hit occurred.
            fallen = cur - prev - 1
            if fallen < 0:   # safety, should not happen
                fallen = 0
            res[i] = fallen

        return res