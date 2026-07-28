# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:

        def dfs(root):
             # if recahed at the end then insert the node
            if not root:
                return TreeNode(val)

            # if i got at the end then i need to connect also to the main subtree so root ka left ya right will be TreeNode(root) jo ki eventually root,left ya right karte pauchega though recursion so dfs(left ya right)
            if val < root.val:
                root.left = dfs(root.left)
            else:
                root.right = dfs(root.right)

            return root # finally after joining the subtree and the val that we need to return to dfs function
        return dfs(root)