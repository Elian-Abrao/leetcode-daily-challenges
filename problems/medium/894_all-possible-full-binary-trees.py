from __future__ import annotations

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def allPossibleFBT(self, n: int) -> list[TreeNode | None]:
        if n < 1 or n % 2 == 0:
            return []

        memo: dict[int, list[TreeNode]] = {1: [TreeNode(0)]}

        def build(node_count: int) -> list[TreeNode]:
            if node_count in memo:
                return memo[node_count]

            trees: list[TreeNode] = []

            for left_size in range(1, node_count - 1, 2):
                right_size = node_count - 1 - left_size
                left_trees = build(left_size)
                right_trees = build(right_size)

                for left in left_trees:
                    for right in right_trees:
                        trees.append(TreeNode(0, left, right))

            memo[node_count] = trees
            return trees

        return build(n)