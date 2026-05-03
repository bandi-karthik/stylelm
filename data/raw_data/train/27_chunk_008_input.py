def build_tree_from_preorder_inorder(preorder, inorder):
    if not preorder or not inorder:
        return None

    root_value = preorder[0]
    root = TreeNode(root_value)
    root_index = inorder.index(root_value)
    root.left = build_tree_from_preorder_inorder(preorder[1:root_index + 1], inorder[:root_index])
    root.right = build_tree_from_preorder_inorder(preorder[root_index + 1:], inorder[root_index + 1:])
    return root


class MaxPathSumCalculator:
    def __init__(self):
        self.max_sum = float('-inf')

    def maxpath(self, node):
        if not node:
            return 0

        left_gain = max(self.maxpath(node.left), 0)
        right_gain = max(self.maxpath(node.right), 0)
        self.max_sum = max(self.max_sum, left_gain + right_gain + node.val)
        return node.val + max(left_gain, right_gain)


preorder = [3, 9, 20, 15, 7]
inorder = [9, 3, 15, 20, 7]
root_node = build_tree_from_preorder_inorder(preorder, inorder)
print(preorder_values(root_node, []))
path_calculator = MaxPathSumCalculator()
path_calculator.maxpath(root_node)
print(path_calculator.max_sum)
