    betweeness = calc_betweenness_spark(sp,graph,nodes) 
    btw_sorted = sorted(betweeness.items(), key=lambda x: (-x[1], x[0]))

    with open(btw_out_file,'w') as f:
        for edge,val in btw_sorted:
            f.write(f"('{edge[0]}', '{edge[1]}'),{round(val,5)}\n")
    
    # creatign anew graph from grap
    cur_graph = {}
    for nd in graph:
        cur_graph[nd] = set(graph[nd])

    best_mod = -1.0
    best_comm = None 
