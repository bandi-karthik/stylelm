def find_communities(graph, nodes):
    visited = set()
    communitites = []
    for i in nodes:
        if i not in visited:
            component = []
            q = deque([i])
            visited.add(i)
            while q:
                cur = q.popleft()
                component.append(cur)
                for neigh in graph.get(cur,set()):
                    if neigh not in visited:
                        visited.add(neigh)
                        q.append(neigh)
            communitites.append(sorted(component))
    return communitites

def calc_modulatiy(communities, cur_graph,orig_degrees,m):
    # using modularity for mula given in the assignemtn 
    q = 0.0 
    for c in communities:
        comm_set = set(c)
        for i in c:
            k_i = orig_degrees[i]
            for j in c:
                k_j = orig_degrees[j]
                a_ij = 1  if j in cur_graph.get(i,set()) else 0 
                q = q + a_ij - (k_i*k_j)/ (2.0*m)
    return q/ (2.0*m)
