def max_depth(node):
    if not node:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))


class DiameterCalculator:
    def __init__(self):
        self.best_diameter = 0

    def diameter(self, node):
        def height(current):
            if not current:
                return -1
            left_height = height(current.left)
            right_height = height(current.right)
            self.best_diameter = max(self.best_diameter, left_height + right_height + 2)
            return 1 + max(left_height, right_height)

        height(node)
        print(self.best_diameter)


initial_node = build_tree_from_level_order([3, 9, 20, None, None, 15, 7])
print(max_depth(initial_node))
diameter_calculator = DiameterCalculator()
diameter_calculator.diameter(initial_node)
