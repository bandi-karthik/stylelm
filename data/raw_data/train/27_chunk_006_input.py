class Solution:
    def goodNodes(self, root):
        def dfs(node, max_seen):
            if not node:
                return 0
            good_count = 1 if node.val >= max_seen else 0
            updated_max = max(max_seen, node.val)
            return good_count + dfs(node.left, updated_max) + dfs(node.right, updated_max)

        return dfs(root, root.val)


def right_side_view(root):
    queue = deque([root])
    visible_nodes = []
    while queue:
        level_values = []
        for _ in range(len(queue)):
            current = queue.popleft()
            level_values.append(current.val)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        visible_nodes.append(level_values[-1])
    return visible_nodes


print(right_side_view(root_node))
print(preorder_values(root_node, []))
