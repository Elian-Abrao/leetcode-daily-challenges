from __future__ import annotations

from collections import deque


class Solution:
    def findBottomLeftValue(self, root: TreeNode | None) -> int:
        # BFS is the natural fit: the first node dequeued at each level is
        # exactly the leftmost node of that level, so the value seen at the
        # deepest level is the answer.
        queue: deque[TreeNode] = deque([root])
        bottom_left = root.val  # root is guaranteed non-empty by constraints

        while queue:
            # Snapshot the level size so we only consume nodes from the
            # current level before advancing to the next one.
            level_size = len(queue)

            # The first node of this level is the leftmost one.
            bottom_left = queue[0].val

            for _ in range(level_size):
                node = queue.popleft()
                # Push children left-to-right so order within the next
                # level preserves leftmost-first semantics.
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)

        return bottom_left