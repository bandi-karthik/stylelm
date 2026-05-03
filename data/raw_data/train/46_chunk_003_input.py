def compute_betweenness_spark(spark_context, graph, nodes):
    graph_bc = spark_context.broadcast(graph)
    nodes_rdd = spark_context.parallelize(nodes, max(1, len(nodes) // 10))

    raw_credits = (nodes_rdd
                   .flatMap(lambda root: bfs_edge_credits(graph_bc.value, root))
                   .reduceByKey(lambda a, b: a + b)
                   .mapValues(lambda total: total / 2.0)
                   .collectAsMap())

    graph_bc.unpersist()
    return raw_credits
