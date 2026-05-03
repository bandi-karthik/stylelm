    pair_counts = data.map(lambda x:(x[1],x[0])).groupByKey().flatMap(lambda x: gen_pairs(x[1])).reduceByKey(lambda a,b:a+b).filter(lambda x:x[1]>=threshold)
    edge_list = pair_counts.map(lambda x:x[0]).collect()

    # bulding the adjactent list graph
    graph = {}
    for i,j in edge_list:
        if i not in graph:
            graph[i] = set()
        if j not in graph:
            graph[j] = set()
        graph[i].add(j)
        graph[j].add(i)
