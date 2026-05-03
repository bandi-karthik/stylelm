def is_valid_bst(node, minimum_value, maximum_value):
    if not node:
        return True
    if not (minimum_value < node.val < maximum_value):
        return False
    return (is_valid_bst(node.left, minimum_value, node.val) and
            is_valid_bst(node.right, node.val, maximum_value))


def tree_sum(node):
    if not node:
        return 0
    return node.val + tree_sum(node.left) + tree_sum(node.right)


def kth_smallest_value(root, k):
    ordered_values = []

    def inorder(node):
        if not node or len(ordered_values) == k:
            return
        inorder(node.left)
        if len(ordered_values) < k:
            ordered_values.append(node.val)
        inorder(node.right)

    inorder(root)
    return ordered_values[k - 1]


print(is_valid_bst(initial, float('-inf'), float('inf')))
print(tree_sum(initial))
print(kth_smallest_value(bst_node, 1))
