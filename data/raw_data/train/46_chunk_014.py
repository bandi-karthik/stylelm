    cur_graph = {}
    for nd in graph:
        cur_graph[nd] = set(graph[nd])

    best_mod = -1.0
    best_comm = None 

    while True:
        edge_count = sum(len(i) for i in cur_graph.values())//2
        if edge_count == 0:
            break 
        
        cur_btw = calc_betweenness_local(cur_graph,nodes)
        if not cur_btw:
            break 
    
        max_btw = max(cur_btw.values()) # max value of the betweeness score 
        edges_remove = [i for i,j in cur_btw.items() if j==max_btw]

        for i,j in edges_remove:
            if j in cur_graph.get(i,set()):
                cur_graph[i].discard(j)
            if i in cur_graph.get(j,set()):
                cur_graph[j].discard(i)

        communities = find_communities(cur_graph,nodes)
        modularity = calc_modulatiy(communities,cur_graph,orig_degrees,m)

        if modularity>best_mod:
            best_mod =modularity
            best_comm = communities

    if best_comm is None:
        best_comm = [[i] for i in nodes]

    best_comm.sort(key=lambda x:(len(x),x[0]))

    with open(comm_out_file,'w') as f:
        for c in best_comm:
            line = ', '.join(["'"+uid+"'" for uid in c])
            f.write(line+'\n')

    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
    sp.stop()
