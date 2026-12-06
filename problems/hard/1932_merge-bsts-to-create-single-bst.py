from typing import List, Optional, Set, Dict
import math

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def canMerge(self, trees: List[TreeNode]) -> Optional[TreeNode]:
        root_map: Dict[int, TreeNode] = {}
        for tree in trees:
            root_map[tree.val] = tree
        
        leaf_value_count: Dict[int, int] = {}
        
        for tree in trees:
            if tree.left:
                leaf_value_count[tree.left.val] = leaf_value_count.get(tree.left.val, 0) + 1
            if tree.right:
                leaf_value_count[tree.right.val] = leaf_value_count.get(tree.right.val, 0) + 1
        
        root_candidates = []
        for tree in trees:
            if tree.val not in leaf_value_count:
                root_candidates.append(tree)
        
        if len(root_candidates) != 1:
            return None
        
        overall_root = root_candidates[0]
        
        unused_roots: Set[int] = set(root_map.keys())
        unused_roots.discard(overall_root.val)
        
        def dfs(node: Optional[TreeNode], min_bound: int, max_bound: int) -> bool:
            if not node:
                return True
            
            val = node.val
            if not (min_bound < val < max_bound):
                return False
            
            is_leaf = (node.left is None and node.right is None)
            
            if is_leaf and val in unused_roots:
                subtree_root = root_map[val]
                unused_roots.discard(val)
                node.left = subtree_root.left
                node.right = subtree_root.right
            
            if not dfs(node.left, min_bound, val):
                return False
            if not dfs(node.right, val, max_bound):
                return False
            
            return True
        
        result = dfs(overall_root, -math.inf, math.inf)
        
        if not result or unused_roots:
            return None
        
        return overall_root if result else None