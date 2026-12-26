# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        if not root.left and not root.right:
            return 1

        def count_good(node, current_max):
            if not node:
                return 0

            if node.val >= current_max:
                good = 1
                new_max = node.val
            else:
                good = 0
                new_max = current_max

            left_good = count_good(node.left, new_max)
            right_good = count_good(node.right, new_max)

            return good + left_good + right_good

        return count_good(root, root.val)