from collections import deque
from typing import Optional, List

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree_bfs(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while i < len(values) and queue:
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

result = []
def preorder_collect(node):
    global result
    if not node:
        return
    result.append(node.val)
    preorder_collect(node.left)
    preorder_collect(node.right)

root = build_tree_bfs([3, 9, 20, None, None, 15, 7])
result = []
preorder_collect(root)

# Build BST from array by inserting one by one
def build_bst(values):
    if not values:
        return None
    root = TreeNode(values[0])
    for val in values[1:]:
        cur = root
        while True:
            if val < cur.val:
                if cur.left is None:
                    cur.left = TreeNode(val)
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = TreeNode(val)
                    break
                cur = cur.right
    return root

bst_root = build_bst([3, 1, 4, 2])
result = []
preorder_collect(bst_root)
print(result)

# Invert binary tree
def invert_tree(node):
    if not node:
        return
    node.left, node.right = node.right, node.left
    invert_tree(node.left)
    invert_tree(node.right)

# Tree depth (number of nodes on longest path to leaf)
def max_depth(node):
    if not node:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))

tree = build_tree_bfs([3, 9, 20, None, None, 15, 7])
print(max_depth(tree))

# Diameter of binary tree: longest path between any two nodes
class DiameterSolver:
    def __init__(self):
        self.max_diameter = 0

    def diameter(self, root):
        def height(node):
            if not node:
                return -1
            left_h = height(node.left)
            right_h = height(node.right)
            self.max_diameter = max(self.max_diameter, (1 + left_h) + (1 + right_h))
            return 1 + max(left_h, right_h)
        height(root)
        return self.max_diameter

solver = DiameterSolver()
print(solver.diameter(tree))

# Check if two trees are identical via preorder traversal comparison
def get_preorder(node):
    result = []
    def traverse(n):
        if not n:
            result.append(None)
            return
        result.append(n.val)
        traverse(n.left)
        traverse(n.right)
    traverse(node)
    return result

print('identical' if get_preorder(tree) == get_preorder(tree) else 'not identical')

# Recursive identical tree check
def is_identical(node1, node2):
    if not node1 and not node2:
        return True
    if not node1 or not node2 or node1.val != node2.val:
        return False
    return is_identical(node1.left, node2.left) and is_identical(node1.right, node2.right)

print(is_identical(tree, tree))

# Check if one tree is a subtree of another
def is_subtree(tree, subtree):
    if not tree:
        return False
    if not subtree:
        return True
    if is_identical(tree, subtree):
        return True
    return is_subtree(tree.left, subtree) or is_subtree(tree.right, subtree)

# Check if binary tree is height-balanced
def is_balanced(node):
    if not node:
        return 0
    left_h = is_balanced(node.left)
    if left_h is None:
        return None
    right_h = is_balanced(node.right)
    if right_h is None:
        return None
    if abs(left_h - right_h) > 1:
        return None
    return 1 + max(left_h, right_h)

print(bool(is_balanced(tree)))

# Level-order traversal (BFS)
def level_order(root):
    if not root:
        return []
    queue = deque([root])
    levels = []
    while queue:
        level_size = len(queue)
        level = []
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels

print(level_order(build_tree_bfs([3, 9, 20, None, None, 15, 7])))

# Validate BST
def is_valid_bst(node, min_val=float('-inf'), max_val=float('inf')):
    if not node:
        return True
    if not (min_val < node.val < max_val):
        return False
    return (is_valid_bst(node.left, min_val, node.val) and
            is_valid_bst(node.right, node.val, max_val))

# Sum of all tree nodes
def tree_sum(node):
    if not node:
        return 0
    return node.val + tree_sum(node.left) + tree_sum(node.right)

print(tree_sum(tree))

# Kth smallest element in BST via in-order traversal
def kth_smallest(root, k):
    result = []
    def inorder(node):
        if not node or len(result) >= k:
            return
        inorder(node.left)
        if len(result) < k:
            result.append(node.val)
        inorder(node.right)
    inorder(root)
    return result[k - 1]

print(kth_smallest(bst_root, 1))

# Count good nodes: nodes >= max value on path from root
class GoodNodeCounter:
    def __init__(self):
        self.count = 0

    def count_good(self, root):
        def dfs(node, path_max):
            if not node:
                return
            if node.val >= path_max:
                self.count += 1
            new_max = max(node.val, path_max)
            dfs(node.left, new_max)
            dfs(node.right, new_max)
        dfs(root, root.val)
        return self.count

# Right-side view: last node at each level
def right_side_view(root):
    if not root:
        return []
    queue = deque([root])
    view = []
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:
                view.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return view

# Lowest common ancestor in BST
def lca_bst(root, p, q):
    if not root:
        return None
    if p.val < root.val and q.val < root.val:
        return lca_bst(root.left, p, q)
    if p.val > root.val and q.val > root.val:
        return lca_bst(root.right, p, q)
    return root.val

# Lowest common ancestor in general binary tree
def lca_binary_tree(node, p, q):
    if not node or node == p or node == q:
        return node
    left = lca_binary_tree(node.left, p, q)
    right = lca_binary_tree(node.right, p, q)
    if left and right:
        return node
    return left or right

# Build binary tree from preorder and inorder traversals
def build_from_traversals(preorder, inorder):
    if not preorder or not inorder:
        return None
    root = TreeNode(preorder[0])
    mid = inorder.index(preorder[0])
    root.left = build_from_traversals(preorder[1:mid + 1], inorder[:mid])
    root.right = build_from_traversals(preorder[mid + 1:], inorder[mid + 1:])
    return root

root = build_from_traversals([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
result = []
preorder_collect(root)
print(result)

# Maximum path sum in binary tree
class MaxPathSum:
    def __init__(self):
        self.max_sum = float('-inf')

    def solve(self, node):
        if not node:
            return 0
        left_gain = max(self.solve(node.left), 0)
        right_gain = max(self.solve(node.right), 0)
        self.max_sum = max(self.max_sum, left_gain + right_gain + node.val)
        return node.val + max(left_gain, right_gain)

solver = MaxPathSum()
solver.solve(root)
print(solver.max_sum)
