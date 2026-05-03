class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root, p, q):
        if not root:
            return None
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        return root.val


def lowest_common_ancestor_binary_tree(node, p, q):
    if not node or node == p or node == q:
        return node

    left_result = lowest_common_ancestor_binary_tree(node.left, p, q)
    right_result = lowest_common_ancestor_binary_tree(node.right, p, q)
    if left_result and right_result:
        return node
    return left_result or right_result
