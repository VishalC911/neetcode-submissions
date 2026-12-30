# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # io = []

        # def dfs(node):
        #     if not node:
        #         return
        #     dfs(node.left)
        #     io.append(node.val)
        #     dfs(node.right)

        # dfs(root)           

        # return io[k-1]

        def dfs(root, k):
            if not root:
                return
            stack = []
            cur = root
            while True: 
                while cur:
                    stack.append(cur)
                    cur = cur.left
                cur = stack.pop()
                k-=1
                if k == 0:
                    return cur.val
                cur = cur.right
        return dfs(root, k)