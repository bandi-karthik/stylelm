def extract_edges_above_threshold(data_rdd, threshold):
    return (data_rdd
            .map(lambda row: (row[1], row[0]))
            .groupByKey()
            .flatMap(lambda x: generate_user_pairs(x[1]))
            .reduceByKey(lambda a, b: a + b)
            .filter(lambda x: x[1] >= threshold)
            .map(lambda x: x[0])
            .collect())


def edges_to_adjacency(edge_list):
    graph = {}
    for u, v in edge_list:
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    return graph


edge_list = extract_edges_above_threshold(data, threshold)
graph = edges_to_adjacency(edge_list)
