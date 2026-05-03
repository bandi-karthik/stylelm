def run_community_detection(graph, nodes, original_degrees, num_edges):
    working = {n: set(nb) for n, nb in graph.items()}
    best_q, best_comms = -1.0, None
    while True:
        if sum(len(nb) for nb in working.values()) // 2 == 0:
            break
        btw = local_betweenness(working, nodes)
        if not btw:
            break
        threshold = max(btw.values())
        for u, v in [e for e, s in btw.items() if s == threshold]:
            working[u].discard(v)
            working[v].discard(u)
        comms = bfs_components(working, nodes)
        q = modularity_score(comms, working, original_degrees, num_edges)
        if q > best_q:
            best_q, best_comms = q, comms
    return best_comms or [[n] for n in nodes]


best_comm = run_community_detection(graph, nodes, original_degrees, m)
best_comm.sort(key=lambda c: (len(c), c[0]))

with open(comm_out_file, 'w') as f:
    for community in best_comm:
        f.write(', '.join(f"'{uid}'" for uid in community) + '\n')

end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
