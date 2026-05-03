def bfs_edge_credits(graph, source):
    level = {source: 0}
    shortest_paths = {source: 1.0}
    parents = {source: []}
    queue = deque([source])
    traversal_order = []

    while queue:
        node = queue.popleft()
        traversal_order.append(node)
        for neighbor in graph.get(node, set()):
            if neighbor not in level:
                level[neighbor] = level[node] + 1
                shortest_paths[neighbor] = 0.0
                parents[neighbor] = []
                queue.append(neighbor)
            if level[neighbor] == level[node] + 1:
                shortest_paths[neighbor] += shortest_paths[node]
                parents[neighbor].append(node)

    node_credits = {n: 1.0 for n in traversal_order}
    node_credits[source] = 0.0
    edge_credits = []

    for node in reversed(traversal_order):
        for parent in parents.get(node, []):
            credit = node_credits[node] * (shortest_paths[parent] / shortest_paths[node])
            edge_credits.append((tuple(sorted([node, parent])), credit))
            node_credits[parent] += credit

    return edge_credits
