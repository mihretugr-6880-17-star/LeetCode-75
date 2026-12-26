# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        if not root.left and not root.right:
            return 1

        row = [root]
        row_number = 1
        max_sum = root.val
        level1 = 1

        while row:
            row_sum = 0
            next_row = []

            for node in row:
                row_sum += node.val

                if node.left:
                    next_row.append(node.left)
                if node.right:
                    next_row.append(node.right)

            if row_sum > max_sum:
                max_sum = row_sum
                level1 = row_number

            row = next_row
            row_number += 1
    
        return level1