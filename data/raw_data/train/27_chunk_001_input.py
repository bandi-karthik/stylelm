from collections import deque


class Tree:
    def __init__(self, value=0, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right


def build_tree_from_level_order(values):
    root = Tree(values[0])
    queue = deque([root])
    index = 1
    while index < len(values) and queue:
        current = queue.popleft()
        if values[index] is not None:
            current.left = Tree(values[index])
            queue.append(current.left)
        index += 1

        if index < len(values) and values[index] is not None:
            current.right = Tree(values[index])
            queue.append(current.right)
        index += 1
    return root


def preorder_values(node, values=None):
    if values is None:
        values = []
    if not node:
        return values
    values.append(node.val)
    preorder_values(node.left, values)
    preorder_values(node.right, values)
    return values


def insert_bst(root, value):
    current = root
    while True:
        if value < current.val:
            if current.left is None:
                current.left = Tree(value)
                return
            current = current.left
        else:
            if current.right is None:
                current.right = Tree(value)
                return
            current = current.right


def invert_tree(node):
    if not node:
        return
    node.left, node.right = node.right, node.left
    invert_tree(node.left)
    invert_tree(node.right)


root_node = build_tree_from_level_order([3, 9, 20, None, None, 15, 7])
bst_node = Tree(3)
for value in [1, 4, 2]:
    insert_bst(bst_node, value)
print(preorder_values(bst_node))
invert_tree(root_node)
