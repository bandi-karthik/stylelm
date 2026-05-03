if __name__ == "__main__":
    start_time = time.time()
    threshold = int(sys.argv[1])
    inp_file = sys.argv[2]
    btw_out_file = sys.argv[3]
    comm_out_file = sys.argv[4]

    sp = SparkContext(appName='task2')
    sp.setLogLevel("ERROR")

    # inpt file read
    rdd = sp.textFile(inp_file)
    header = rdd.first()
    data = rdd.filter(lambda x:x!=header).map(lambda x:x.split(','))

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

    nodes = sorted(graph.keys())
    m = len(edge_list)

    orig_degrees = {}
    for nd in nodes:
        orig_degrees[nd] = len(graph[nd])
