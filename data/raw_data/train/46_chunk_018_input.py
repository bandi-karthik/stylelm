def distributed_betweenness(spark_context, graph, nodes):
    graph_broadcast = spark_context.broadcast(graph)
    parallelism = max(1, len(nodes) // 10)
    nodes_rdd = spark_context.parallelize(nodes, parallelism)
    scores = (nodes_rdd
              .flatMap(lambda root: bfs_edge_credits(graph_broadcast.value, root))
              .reduceByKey(lambda a, b: a + b)
              .mapValues(lambda x: x / 2.0)
              .collectAsMap())
    graph_broadcast.unpersist()
    return scores


node_list = sorted(graph.keys())
node_degrees = {n: len(graph[n]) for n in node_list}
betweenness = distributed_betweenness(spark_context, graph, node_list)
