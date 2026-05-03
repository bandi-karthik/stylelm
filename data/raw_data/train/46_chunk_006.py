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
