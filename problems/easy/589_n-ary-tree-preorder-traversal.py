from __future__ import annotations

from typing import List

class Solution:
    def preorder(self, root: 'Node') -> List[int]:
        # Empty tree yields an empty traversal.
        if root is None:
            return []

        result: List[int] = []
        stack = [root]

        # Iterative preorder avoids recursion-depth concerns for tall trees.
        while stack:
            node = stack.pop()
            result.append(node.val)

            # Push children in reverse order so the first child is processed first.
            children = node.children or []
            for child in reversed(children):
                stack.append(child)

        return result