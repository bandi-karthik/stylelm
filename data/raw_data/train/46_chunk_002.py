# cmgnfrom bottom to up to cal the betweeness credits score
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
