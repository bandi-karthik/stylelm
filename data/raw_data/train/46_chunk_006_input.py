def compute_modularity(communities, graph, node_degrees, num_edges):
    total = 0.0
    for community in communities:
        for node_i in community:
            for node_j in community:
                actual_edge = 1 if node_j in graph.get(node_i, set()) else 0
                expected_edge = (node_degrees[node_i] * node_degrees[node_j]) / (2.0 * num_edges)
                total += actual_edge - expected_edge
    return total / (2.0 * num_edges)
