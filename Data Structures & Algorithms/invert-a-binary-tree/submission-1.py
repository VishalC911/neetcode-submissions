# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        queue = deque([root])
        #while there is something on the queue
        while queue: 
            #pop the node from the queue
            node = queue.popleft()
            tmp = node.left
            node.left = node.right
            node.right = tmp
            if node.left:
                #adds the right and left node to the queue so those can be swapped
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return root

            



        