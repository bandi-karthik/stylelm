from collections import deque


def breadth_first_traversal(graph, start_node):
    visited = {start_node}
    queue = deque([start_node])
    order = []

    while queue:
        current_node = queue.popleft()
        order.append(current_node)
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def breadth_first_levels(graph, start_node):
    visited = {start_node}
    queue = deque([start_node])
    levels = []

    while queue:
        current_level = []
        for _ in range(len(queue)):
            current_node = queue.popleft()
            current_level.append(current_node)
            for neighbor in graph[current_node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        levels.append(current_level)
    return levels


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E'],
}

print(*breadth_first_traversal(graph, 'A'), end=' ')
print(breadth_first_levels(graph, 'A'))
