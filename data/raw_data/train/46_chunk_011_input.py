def build_graph_from_coratings(data_rdd, threshold):
    edge_list = (data_rdd
                 .map(lambda row: (row[1], row[0]))
                 .groupByKey()
                 .flatMap(lambda x: generate_user_pairs(x[1]))
                 .reduceByKey(lambda a, b: a + b)
                 .filter(lambda x: x[1] >= threshold)
                 .map(lambda x: x[0])
                 .collect())
    graph = {}
    for u, v in edge_list:
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    return graph, edge_list


graph, edge_list = build_graph_from_coratings(data, threshold)
nodes = sorted(graph.keys())
m = len(edge_list)
original_degrees = {node: len(graph[node]) for node in nodes}

betweenness = compute_betweenness_spark(spark_context, graph, nodes)
write_betweenness(btw_out_file, betweenness)
