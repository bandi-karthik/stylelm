def bfs_creds(graph_val, root):
    level = {root:0}
    num_sp = {root:1.0}
    parents = {root:[]}
    queue = deque([root])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        cur_level = level[node]
        for i in graph_val.get(node,set()):
            if i not in level:
                level[i] = cur_level+1
                num_sp[i] = 0.0 
                parents[i] = []
                queue.append(i)
            if level[i]==cur_level + 1:
                num_sp[i] = num_sp[i]+ num_sp[node]
                parents[i].append(node)

    credit = {}
    for i in order:
        credit[i] = 1.0 
    credit[root] = 0.0 

    edge_credits = []
    for i in reversed(order):
        for j in parents.get(i,[]):
            k = credit[i]*(num_sp[j]/ num_sp[i])
            edge_key = tuple(sorted([i,j]))
            edge_credits.append((edge_key,k))
            credit[j] = credit[j]+k 

    return edge_credits

def calc_betweenness_local(graph,nodes):
    total = {}
    for i in nodes:
        credits = bfs_creds(graph,i)
        for j, val in credits:
            total[j] = total.get(j,0.0)+val 
    
    for edge in total:
        total[edge] = total[edge]/2.0 # as per prof notes I am dividng this by 2 because it is undirected graphthe edge count is twice 

    return total 
