import functools
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:
        @functools.cache
        def traverse(node, is_robbed):
            amount = 0
            if is_robbed:
                amount += node.val

            for child in (node.left, node.right):
                if child is None:
                    continue
                if is_robbed:
                    amount += traverse(child, False)
                else:
                    amount += max(traverse(child, True), traverse(child, False))

            return amount

        return max(traverse(root, False), traverse(root, True))


