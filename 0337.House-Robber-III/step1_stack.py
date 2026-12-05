class Solution:
    def rob(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        amounts = {None: (0, 0)}
        stack = [(root, False)]

        while stack:
            node, visited = stack.pop()
            if node is None:
                continue

            if visited:
                left_rob, left_skip = amounts[node.left]
                right_rob, right_skip = amounts[node.right]

                robbed = node.val + left_skip + right_skip
                skipped = max(left_rob, left_skip) + max(right_rob, right_skip)

                amounts[node] = (robbed, skipped)
            else:
                stack.append((node, True))
                stack.append((node.right, False))
                stack.append((node.left, False))

        return max(amounts[root])
