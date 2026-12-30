# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def buildTree(self, po: List[int], io: List[int]) -> Optional[TreeNode]:
        if not po or not io:
            return None

        root_val = po[0]
        root = TreeNode(root_val)

        # Find root in inorder to split left/right
        mid = io.index(root_val)

        # Left subtree uses the next mid elements in preorder
        root.left = self.buildTree(po[1:1+mid], io[:mid])
        # Right subtree uses the remaining elements
        root.right = self.buildTree(po[1+mid:], io[mid+1:])

        return root

       
        