from __future__ import annotations

class Solution:
    def isUnivalTree(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        
        target = root.val
        
        def dfs(node: TreeNode | None) -> bool:
            if not node:
                return True
            if node.val != target:
                return False
            return dfs(node.left) and dfs(node.right)
        
        return dfs(root)