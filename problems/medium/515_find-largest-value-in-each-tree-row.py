from __future__ import annotations

from collections import deque
from typing import List, Optional


class TreeNode:
    """Binary tree node as defined by LeetCode."""
    def __init__(self, val: int = 0, left: Optional[TreeNode] = None, right: Optional[TreeNode] = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        """
        Returns a list of the maximum value in each row of the tree.
        Uses BFS (level-order traversal) to process one level at a time,
        tracking the largest value per row.

        Complexity:
            Time:  O(N) where N is number of nodes — each node visited once.
            Space: O(W) where W is max width of the tree — queue holds at most one level.
        """
        if not root:
            return []

        result: List[int] = []
        # Use a deque for O(1) pops from the left during BFS.
        queue: deque[TreeNode] = deque()
        queue.append(root)

        while queue:
            # Process the entire current level.
            level_size = len(queue)
            # For each level, we initialise the max with the smallest possible integer
            # to handle any node value in the valid range.
            row_max = -(2**31) - 1  # One less than minimum possible value per constraints.
            # Alternative: float('-inf') but we keep integer types for clarity.

            for _ in range(level_size):
                node = queue.popleft()
                # Update row maximum.
                if node.val > row_max:
                    row_max = node.val

                # Enqueue children for the next level (order doesn't matter for max).
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            # After processing the level, row_max holds the largest value for this row.
            result.append(row_max)

        return result