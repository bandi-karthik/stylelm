def bfs_and_backpropagate(graph, source):
    distances = {source: 0}
    path_counts = {source: 1.0}
    parent_map = {source: []}
    queue = deque([source])
    visit_order = []

    while queue:
        current = queue.popleft()
        visit_order.append(current)
        for neighbor in graph.get(current, set()):
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                path_counts[neighbor] = 0.0
                parent_map[neighbor] = []
                queue.append(neighbor)
            if distances[neighbor] == distances[current] + 1:
                path_counts[neighbor] += path_counts[current]
                parent_map[neighbor].append(current)

    node_credit = {n: 1.0 for n in visit_order}
    node_credit[source] = 0.0
    credits = []
    for node in reversed(visit_order):
        for parent in parent_map.get(node, []):
            c = node_credit[node] * (path_counts[parent] / path_counts[node])
            credits.append((tuple(sorted([node, parent])), c))
            node_credit[parent] += c
    return credits


def local_betweenness(graph, nodes):
    totals = {}
    for node in nodes:
        for edge, val in bfs_and_backpropagate(graph, node):
            totals[edge] = totals.get(edge, 0.0) + val
    return {edge: score / 2.0 for edge, score in totals.items()}
