def build_corated_graph(spark_context, data_rdd, threshold):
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


if __name__ == "__main__":
    start_time = time.time()
    threshold = int(sys.argv[1])
    inp_file = sys.argv[2]
    btw_out_file = sys.argv[3]
    comm_out_file = sys.argv[4]

    spark_context = SparkContext(appName='task2')
    spark_context.setLogLevel("ERROR")

    raw_rdd = spark_context.textFile(inp_file)
    header = raw_rdd.first()
    data = raw_rdd.filter(lambda row: row != header).map(lambda row: row.split(','))

    graph, edge_list = build_corated_graph(spark_context, data, threshold)
    nodes = sorted(graph.keys())
    original_degrees = {node: len(neighbors) for node, neighbors in graph.items()}
    m = len(edge_list)
