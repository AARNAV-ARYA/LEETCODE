# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructFromPrePost(self, preorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        
        postmap  = {v: i for i,v in enumerate(postorder)}

        def dfs(preL, preR, postL, postR):

            if preL > preR:
                return None

            if preL == preR: # means there is only one node
                return TreeNode(preorder[preL])

            root = TreeNode(preorder[preL])

            leftroot = preorder[preL + 1]
            idx = postmap[leftroot]
            left_size = idx - postL +1

            root.left = dfs(
                preL + 1,
                preL + left_size,
                postL,
                idx
            )

            root.right = dfs(
                preL + left_size +1,
                preR,
                idx +1,
                postR -1
            )

            return root

        return dfs(0 , len(preorder) -1 , 0 , len(postorder) -1 )


