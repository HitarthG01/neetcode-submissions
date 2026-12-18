# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if root is None:
            return False

        def helper(p, q):
            if p.val == q.val:
                pass
            else:
                return False

            if p.right is not None and q.right is not None:
                if p.right.val == q.right.val:
                    if helper(p.right, q.right):
                        pass
                    else:
                        return False
                else:
                    return False
            elif p.right is None and q.right is None:
                pass
            else:
                return False
            if p.left is not None and q.left is not None:
                if p.left.val == q.left.val:
                    if helper(p.left, q.left):
                        pass
                    else:
                        return False
                else:
                    return False
            elif p.left is None and q.left is None:
                pass
            else:
                return False
            return True

        if helper(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)