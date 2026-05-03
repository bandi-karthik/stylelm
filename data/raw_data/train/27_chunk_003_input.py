def serialize_preorder(node, output=None):
    if output is None:
        output = []
    if not node:
        output.append(None)
        return output
    output.append(node.val)
    serialize_preorder(node.left, output)
    serialize_preorder(node.right, output)
    return output


def are_identical(first_node, second_node):
    if not first_node and not second_node:
        return True
    if not first_node or not second_node or first_node.val != second_node.val:
        return False
    return are_identical(first_node.left, second_node.left) and are_identical(first_node.right, second_node.right)


class SubtreeChecker:
    def is_same_tree(self, first_node, second_node):
        return are_identical(first_node, second_node)

    def is_subtree(self, tree, subtree):
        if not subtree:
            return True
        if not tree:
            return False
        if self.is_same_tree(tree, subtree):
            return True
        return self.is_subtree(tree.left, subtree) or self.is_subtree(tree.right, subtree)


first = serialize_preorder(initial_node)
second = serialize_preorder(initial_node)
print('identical' if first == second else 'not identical')
are_identical(initial_node, initial_node)
