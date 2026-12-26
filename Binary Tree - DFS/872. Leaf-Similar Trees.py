# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        if not root1 and not root2:
            return True

        if not root1 or not root2:
            return False

        if not root1.left and root1.right and not root2.left and not root2.right:
            if root1.val == root2.val:
                return True
            else:
                return False

        def get_leaves(node, leaves):
            if not node:
                return

            if not node.left and not node.right:
                leaves.append(node.val)
                return

            get_leaves(node.left, leaves)
            get_leaves(node.right, leaves)

        leaves1 = []
        leaves2 = []

        get_leaves(root1, leaves1)
        get_leaves(root2, leaves2)

        if leaves1 == leaves2:
            return True
        else:
            return False