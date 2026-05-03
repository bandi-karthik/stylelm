def calc_betweenness_spark(sc,graph,nodes):
    graph_broad = sc.broadcast(graph)
    nodes_rdd = sc.parallelize(nodes, max(1, len(nodes)//10))

    def bfs_from_root(root):
        return bfs_creds(graph_broad.value,root)
    
    betweenness = nodes_rdd.flatMap(bfs_from_root).reduceByKey(lambda a,b:a+b).mapValues(lambda x:x/2.0).collectAsMap()

    graph_broad.unpersist() # removing the cache load
    return betweenness
