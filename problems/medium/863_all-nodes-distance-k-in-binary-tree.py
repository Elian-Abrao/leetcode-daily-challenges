from __future__ import annotations
from collections import deque
from typing import List

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        """
        Return all node values that are exactly k distance away from the target node.
        Build a parent map so we can traverse upwards, then BFS from the target.
        """
        # Build parent pointers for every node using iterative DFS.
        parent = {}
        stack = [root]
        parent[root] = None  # root has no parent
        while stack:
            node = stack.pop()
            # Record parent for children before pushing them.
            if node.left:
                parent[node.left] = node
                stack.append(node.left)
            if node.right:
                parent[node.right] = node
                stack.append(node.right)

        # BFS from the target node, tracking distance.
        result = []
        visited = {target}
        queue = deque([(target, 0)])  # (node, distance from target)

        while queue:
            node, dist = queue.popleft()
            if dist == k:
                result.append(node.val)
                # No need to explore further from this node;
                # distances from its neighbors would exceed k.
                continue
            # Explore all three possible directions: left, right, parent.
            for neighbor in (node.left, node.right, parent.get(node)):
                if neighbor and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))

        return result