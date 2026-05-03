def girvan_newman(graph, nodes, original_degrees, num_edges):
    working_graph = {node: set(neighbors) for node, neighbors in graph.items()}
    best_modularity = -1.0
    best_communities = None

    while True:
        total_edges = sum(len(neighbors) for neighbors in working_graph.values()) // 2
        if total_edges == 0:
            break

        betweenness = compute_betweenness_local(working_graph, nodes)
        if not betweenness:
            break

        max_score = max(betweenness.values())
        edges_to_remove = [edge for edge, score in betweenness.items() if score == max_score]

        for u, v in edges_to_remove:
            working_graph[u].discard(v)
            working_graph[v].discard(u)

        communities = find_connected_components(working_graph, nodes)
        modularity = compute_modularity(communities, working_graph, original_degrees, num_edges)

        if modularity > best_modularity:
            best_modularity = modularity
            best_communities = communities

    return best_communities


best_comm = girvan_newman(graph, nodes, original_degrees, m)
