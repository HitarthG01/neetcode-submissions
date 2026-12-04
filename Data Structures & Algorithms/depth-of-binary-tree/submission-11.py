# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        R_depth = 0
        L_depth = 0

        if root != None:
            R_depth = self.maxDepth(root.right)
            L_depth = self.maxDepth(root.left)

        elif root is None:
            return 0

        return max(R_depth, L_depth) + 1
