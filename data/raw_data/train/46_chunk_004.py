def calc_betweenness_local(graph,nodes):
    total = {}
    for i in nodes:
        credits = bfs_creds(graph,i)
        for j, val in credits:
            total[j] = total.get(j,0.0)+val 
    
    for edge in total:
        total[edge] = total[edge]/2.0 # as per prof notes I am dividng this by 2 because it is undirected graphthe edge count is twice 

    return total 
