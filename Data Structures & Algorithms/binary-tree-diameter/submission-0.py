# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        self.diameter = 0

        def diameter_func(root):
            if root is None:
                return 0
            else:
                R_depth = diameter_func(root.right)
                L_depth = diameter_func(root.left)
                self.diameter = max(self.diameter, R_depth + L_depth)
            return max(R_depth, L_depth) + 1

        diameter_func(root)
        return self.diameter
