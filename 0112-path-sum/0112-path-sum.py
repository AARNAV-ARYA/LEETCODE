# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        sum1 = 0 
        if not root:
            return False

        sum1 += root.val

        if not root.left and not root.right:
            return sum1 == targetSum


        return (
            self.hasPathSum(root.left, targetSum- sum1) 
            or
            self.hasPathSum(root.right, targetSum - sum1)
        )