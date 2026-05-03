def traverse_adjacency_map(adjacency_map, start_value):
    visited = set()

    def dfs(value):
        if value in visited:
            return
        print(value, end=' ')
        visited.add(value)
        for neighbor in adjacency_map.get(value, []):
            dfs(neighbor)

    dfs(start_value)


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neigh = neighbors if neighbors else []


class GraphCloner:
    def clone_graph(self, input_node):
        if not input_node:
            return None

        cloned_nodes = {}

        def dfs_clone(node):
            if node in cloned_nodes:
                return cloned_nodes[node]

            new_node = Node(node.val)
            cloned_nodes[node] = new_node
            for neighbor in node.neigh:
                new_node.neigh.append(dfs_clone(neighbor))
            return new_node

        return dfs_clone(input_node)


input_edges = [[2, 4], [1, 3], [2, 4], [1, 3]]
adjacency_map = {}
for index in range(1, len(input_edges) - 1):
    current_edge = input_edges[index]
    adjacency_map[current_edge[-1]] = input_edges[index + 1]
    adjacency_map[current_edge[0]] = input_edges[index - 1]

traverse_adjacency_map(adjacency_map, input_edges[0][0])
