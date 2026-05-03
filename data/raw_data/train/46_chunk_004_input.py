def compute_betweenness_local(graph, nodes):
    accumulated = {}
    for node in nodes:
        for edge, credit in bfs_edge_credits(graph, node):
            accumulated[edge] = accumulated.get(edge, 0.0) + credit
    return {edge: score / 2.0 for edge, score in accumulated.items()}
