# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        path = []
        ans = 0
        def dfs(node):
            nonlocal ans
            if not node:
                return 

            path.append(str(node.val))

            if not node.left and not node.right:
                ans += int("".join(path))
            else:
                dfs(node.left)
                dfs(node.right)

            path.pop()

        dfs(root)

        return ans