def bfs_components(graph, nodes):
    seen = set()
    groups = []
    for start in nodes:
        if start in seen:
            continue
        group = []
        q = deque([start])
        seen.add(start)
        while q:
            n = q.popleft()
            group.append(n)
            for nb in graph.get(n, set()):
                if nb not in seen:
                    seen.add(nb)
                    q.append(nb)
        groups.append(sorted(group))
    return groups


def modularity_score(communities, graph, degrees, m):
    q = 0.0
    for community in communities:
        for u in community:
            for v in community:
                edge = 1 if v in graph.get(u, set()) else 0
                q += edge - (degrees[u] * degrees[v]) / (2.0 * m)
    return q / (2.0 * m)
