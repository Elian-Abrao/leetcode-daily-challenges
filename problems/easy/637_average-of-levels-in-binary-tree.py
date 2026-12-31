from __future__ import annotations

from collections import deque


class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        # Empty tree should yield an empty list (though constraints say n >= 1).
        if root is None:
            return []

        averages: list[float] = []
        # BFS queue processes nodes level by level; deque gives O(1) popleft.
        queue: deque[TreeNode] = deque([root])

        while queue:
            # Fix the level size before iterating since children get appended during the loop.
            level_size = len(queue)
            level_sum = 0  # Python ints don't overflow, safe with 2^31 values * 10^4 nodes.

            for _ in range(level_size):
                node = queue.popleft()
                level_sum += node.val
                # Only enqueue existing children to avoid None checks on pop.
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)

            # True division gives float, which satisfies the 1e-5 tolerance.
            averages.append(level_sum / level_size)

        return averages