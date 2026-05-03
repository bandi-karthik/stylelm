# getng the connected components in breadth first search 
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
