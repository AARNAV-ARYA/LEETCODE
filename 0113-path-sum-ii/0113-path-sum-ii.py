# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        
        path = []
        ans = []
        curr_sum = 0

        def dfs(node):
            nonlocal ans , path , curr_sum
            if not node:
                return 
            
            path.append(node.val)
            curr_sum += node.val

            if not node.left and not node.right and curr_sum == targetSum:
                ans.append(path[:]) #[:] is imp because down pop is also there making last element vanish 
            
            dfs(node.left), 
            dfs(node.right)
            curr_sum -= node.val
            path.pop()

        dfs(root)
        return ans 