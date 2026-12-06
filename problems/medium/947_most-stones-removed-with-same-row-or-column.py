from typing import List

class Solution:
    def removeStones(self, stones: List[List[int]]) -> int:
        n = len(stones)
        if n <= 1:
            # With 0 or 1 stone, nothing can be removed.
            return 0

        # --- Union-Find (Disjoint Set) ---
        # Use dictionaries to store parent and rank only for nodes we encounter.
        parent: dict[int, int] = {}
        rank: dict[int, int] = {}

        def find(x: int) -> int:
            # Find with path compression (iterative to avoid recursion depth)
            root = x
            while parent[root] != root:
                root = parent[root]
            # Path compression
            while x != root:
                nxt = parent[x]
                parent[x] = root
                x = nxt
            return root

        def union(a: int, b: int) -> None:
            # Ensure both nodes exist in the data structure.
            if a not in parent:
                parent[a] = a
                rank[a] = 0
            if b not in parent:
                parent[b] = b
                rank[b] = 0

            ra, rb = find(a), find(b)
            if ra == rb:
                return
            # Union by rank
            if rank[ra] < rank[rb]:
                parent[ra] = rb
            elif rank[ra] > rank[rb]:
                parent[rb] = ra
            else:
                parent[rb] = ra
                rank[ra] += 1

        # Offset to distinguish row IDs from column IDs.
        # Since coordinates are ≤ 10000, 10001 is a safe offset.
        OFFSET = 10001

        # Connect each stone's row and column.
        for x, y in stones:
            row_id = x
            col_id = y + OFFSET
            union(row_id, col_id)

        # Count the number of connected components among the stones.
        # Each component corresponds to a set of stones that are connected via rows/columns.
        # For each stone, find the root of its row (or column, same component).
        component_roots: set[int] = set()
        for x, y in stones:
            root = find(x)
            component_roots.add(root)

        # Maximum stones that can be removed = total stones - number of components.
        # In each component of size s, we can remove s-1 stones.
        return n - len(component_roots)