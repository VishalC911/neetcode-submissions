# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(root, p, q):
            if not root: 
                return None
            
            #search -> right subtree 
            if p.val < root.val and q.val < root.val:
                left_subtree = dfs(root.left, p, q)
                return left_subtree

            #search -> left subtree 
            if p.val > root.val and q.val > root.val:
                right_subtree = dfs(root.right, p, q)
                return right_subtree

            #split -> root is the lca 
            return root
            

        return dfs(root,p,q)

            

            