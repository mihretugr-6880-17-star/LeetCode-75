# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        if not root.left and not root.right:
            return 0

        self.longest = 0

        def path(node, next_side, steps):
            if not node:
                return 

            if steps > self.longest:
                self.longest = steps

            if next_side == "left":
                path(node.left, "right", steps + 1)
                path(node.right, "left", 1)

            else:
                path(node.right, "left", steps + 1)
                path(node.left, "right", 1)

        path(root.left, "right", 1)
        path(root.right, "left", 1)

        return self.longest