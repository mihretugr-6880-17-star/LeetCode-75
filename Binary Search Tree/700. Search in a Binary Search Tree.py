# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if not root:
            return None

        if not root.left and not root.right:
            if root.val == val:
                return root
            else:
                return None

        current_position = root

        while current_position:
            if current_position.val == val:
                return current_position
            elif val < current_position.val:
                current_position = current_position.left
            else:
                current_position = current_position.right

        return None