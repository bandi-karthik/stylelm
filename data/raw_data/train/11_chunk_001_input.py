import sys
import time
from itertools import combinations
from pyspark.sql import SparkSession
from graphframes import GraphFrame


def generate_user_pairs(users):
    sorted_users = sorted(users)
    return [((left_user, right_user), 1) for left_user, right_user in combinations(sorted_users, 2)]


def load_distinct_user_business_pairs(spark_context, input_path):
    raw_lines = spark_context.textFile(input_path)
    header = raw_lines.first()
    return (raw_lines
            .filter(lambda line: line != header)
            .map(lambda line: line.split(','))
            .distinct())


def build_graph_edges(data_rdd, threshold):
    frequent_pairs = (data_rdd
                      .map(lambda row: (row[1], row[0]))
                      .groupByKey()
                      .flatMap(lambda row: generate_user_pairs(row[1]))
                      .reduceByKey(lambda left, right: left + right)
                      .filter(lambda row: row[1] >= threshold)
                      .map(lambda row: row[0])
                      .collect())

    vertices = set()
    directed_edges = []
    for user_one, user_two in frequent_pairs:
        vertices.update([user_one, user_two])
        directed_edges.extend([(user_one, user_two), (user_two, user_one)])
    return vertices, directed_edges


def write_communities(communities, output_path):
    ordered_communities = sorted(communities, key=lambda group: (len(group), group[0]))
    with open(output_path, 'w') as output_file:
        for community in ordered_communities:
            output_file.write(', '.join(f"'{user_id}'" for user_id in community) + '\n')


if __name__ == "__main__":
    start_time = time.time()
    threshold = int(sys.argv[1])
    input_file = sys.argv[2]
    output_file = sys.argv[3]

    spark = SparkSession.builder.appName('task1').getOrCreate()
    sc = spark.sparkContext
    sc.setLogLevel('ERROR')

    user_business_pairs = load_distinct_user_business_pairs(sc, input_file)
    node_ids, graph_edges = build_graph_edges(user_business_pairs, threshold)

    vertices_df = spark.createDataFrame([(node_id,) for node_id in node_ids], ['id'])
    edges_df = spark.createDataFrame(graph_edges, ['src', 'dst'])

    graph = GraphFrame(vertices_df, edges_df)
    labels = graph.labelPropagation(maxIter=5)
    communities = (labels.rdd
                   .map(lambda row: (row['label'], row['id']))
                   .groupByKey()
                   .map(lambda row: sorted(row[1]))
                   .collect())

    write_communities(communities, output_file)
    print(f"Duration: {time.time() - start_time}")
    spark.stop()
