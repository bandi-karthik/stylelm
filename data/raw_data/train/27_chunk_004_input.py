def balanced_tree_height(node):
    if not node:
        return -1

    left_height = balanced_tree_height(node.left)
    if left_height is None:
        return None

    right_height = balanced_tree_height(node.right)
    if right_height is None:
        return None

    if abs(left_height - right_height) > 1:
        return None
    return 1 + max(left_height, right_height)


def level_order_values(root):
    queue = deque([root])
    levels = []
    while queue:
        current_level = []
        for _ in range(len(queue)):
            current = queue.popleft()
            current_level.append(current.val)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        levels.append(current_level)
    return levels


initial = build_tree_from_level_order([3, 9, 20, None, None, 15, 7])
print(preorder_values(initial, []))
print(bool(balanced_tree_height(initial)))
print(level_order_values(initial))
