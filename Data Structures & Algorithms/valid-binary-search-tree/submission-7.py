# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def is_valid(root, low, high):
            #If we hit base case we good so far no false yet 
            if not root: 
                return True
            
            if not (low < root.val < high):
                return False

            left = is_valid(root.left, low, root.val)
            right = is_valid(root.right, root.val, high)

            return left and right

        return is_valid(root, float('-inf'), float('inf'))




        
       
                
        