# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        if not root.left and not root.right:
            return [root.val]

        visible_numbers = []

        def path(node, level):
            if not node:
                return

            if level == len(visible_numbers):
                visible_numbers.append(node.val)

            path(node.right, level + 1)
            path(node.left, level + 1)

        path(root, 0)

        return visible_numbers