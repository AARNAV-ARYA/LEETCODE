# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        ans = 0
        def count(node , remaining):
            nonlocal ans 
            if not node:
                return 

            remaining -= node.val

            if remaining == 0:
                ans += 1

            count(node.left , remaining)
            count(node.right, remaining)


        def dfs(node):

            if not node:
                return 

            count(node,targetSum)

            dfs(node.left)
            dfs(node.right)


        dfs(root)
        return ans 