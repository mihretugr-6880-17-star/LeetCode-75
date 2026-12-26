# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        if not root:
            return 0

        if not root.left and not root.right:
            if root.val == targetSum:
                return 1
            else:
                return 0

        past_sums = {0: 1}

        def dfs(node, current_sum):
            if not node:
                return 0

            current_sum = current_sum + node.val
            needed = current_sum - targetSum

            if needed in past_sums:
                count = past_sums[needed]
            else:
                count = 0

            if current_sum in past_sums:
                past_sums[current_sum] = past_sums[current_sum] + 1
            else:
                past_sums[current_sum] = 1

            left_count = dfs(node.left, current_sum)
            right_count = dfs(node.right, current_sum)


            past_sums[current_sum] = past_sums[current_sum] - 1

            return count + left_count + right_count

        return dfs(root, 0)