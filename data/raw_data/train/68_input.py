import sys
import time
from collections import deque
from pyspark import SparkContext


def generate_user_pairs(users):
    ordered_users = sorted(list(users))
    pairs = []
    for first_index in range(len(ordered_users)):
        for second_index in range(first_index + 1, len(ordered_users)):
            pairs.append(((ordered_users[first_index], ordered_users[second_index]), 1))
    return pairs


def calculate_edge_credits(graph, root):
    levels = {root: 0}
    path_counts = {root: 1.0}
    parents = {root: []}
    queue = deque([root])
    traversal_order = []

    while queue:
        node = queue.popleft()
        traversal_order.append(node)
        next_level = levels[node] + 1
        for neighbor in graph.get(node, set()):
            if neighbor not in levels:
                levels[neighbor] = next_level
                path_counts[neighbor] = 0.0
                parents[neighbor] = []
                queue.append(neighbor)
            if levels[neighbor] == next_level:
                path_counts[neighbor] += path_counts[node]
                parents[neighbor].append(node)

    node_credit = {node: 1.0 for node in traversal_order}
    node_credit[root] = 0.0
    edge_credits = []

    for node in reversed(traversal_order):
        for parent in parents.get(node, []):
            credit = node_credit[node] * (path_counts[parent] / path_counts[node])
            edge = tuple(sorted((node, parent)))
            edge_credits.append((edge, credit))
            node_credit[parent] += credit

    return edge_credits


def calculate_betweenness_parallel(sc, graph, nodes):
    broadcast_graph = sc.broadcast(graph)
    node_rdd = sc.parallelize(nodes, max(1, len(nodes) // 10))
    betweenness = (node_rdd
                   .flatMap(lambda root: calculate_edge_credits(broadcast_graph.value, root))
                   .reduceByKey(lambda first, second: first + second)
                   .mapValues(lambda value: value / 2.0)
                   .collectAsMap())
    broadcast_graph.unpersist()
    return betweenness


def calculate_betweenness_local(graph, nodes):
    totals = {}
    for node in nodes:
        for edge, credit in calculate_edge_credits(graph, node):
            totals[edge] = totals.get(edge, 0.0) + credit
    return {edge: value / 2.0 for edge, value in totals.items()}


def find_connected_components(graph, nodes):
    visited = set()
    components = []

    for node in nodes:
        if node in visited:
            continue
        component = []
        queue = deque([node])
        visited.add(node)
        while queue:
            current = queue.popleft()
            component.append(current)
            for neighbor in graph.get(current, set()):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        components.append(sorted(component))

    return components


def calculate_modularity(communities, graph, original_degrees, edge_count):
    modularity = 0.0
    for community in communities:
        for first_node in community:
            first_degree = original_degrees[first_node]
            for second_node in community:
                second_degree = original_degrees[second_node]
                adjacency = 1 if second_node in graph.get(first_node, set()) else 0
                modularity += adjacency - (first_degree * second_degree) / (2.0 * edge_count)
    return modularity / (2.0 * edge_count)


def build_graph(edges):
    graph = {}
    for first, second in edges:
        graph.setdefault(first, set()).add(second)
        graph.setdefault(second, set()).add(first)
    return graph


if __name__ == "__main__":
    start_time = time.time()

    threshold = int(sys.argv[1])
    input_file = sys.argv[2]
    betweenness_output = sys.argv[3]
    community_output = sys.argv[4]

    spark_context = SparkContext(appName="task2")
    spark_context.setLogLevel("ERROR")

    raw_data = spark_context.textFile(input_file)
    header = raw_data.first()
    rows = raw_data.filter(lambda line: line != header).map(lambda line: line.split(","))

    edge_list = (rows
                 .map(lambda row: (row[1], row[0]))
                 .groupByKey()
                 .flatMap(lambda row: generate_user_pairs(row[1]))
                 .reduceByKey(lambda first, second: first + second)
                 .filter(lambda row: row[1] >= threshold)
                 .map(lambda row: row[0])
                 .collect())

    original_graph = build_graph(edge_list)
    nodes = sorted(original_graph.keys())
    edge_count = len(edge_list)
    original_degrees = {node: len(original_graph[node]) for node in nodes}

    betweenness = calculate_betweenness_parallel(spark_context, original_graph, nodes)
    sorted_betweenness = sorted(betweenness.items(), key=lambda row: (-row[1], row[0]))

    with open(betweenness_output, "w") as output:
        for edge, value in sorted_betweenness:
            output.write(f"('{edge[0]}', '{edge[1]}'),{round(value, 5)}\n")

    current_graph = {node: set(neighbors) for node, neighbors in original_graph.items()}
    best_modularity = -1.0
    best_communities = None

    while True:
        current_edge_count = sum(len(neighbors) for neighbors in current_graph.values()) // 2
        if current_edge_count == 0:
            break

        current_betweenness = calculate_betweenness_local(current_graph, nodes)
        if not current_betweenness:
            break

        highest_betweenness = max(current_betweenness.values())
        edges_to_remove = [edge for edge, value in current_betweenness.items() if value == highest_betweenness]
        for first, second in edges_to_remove:
            current_graph[first].discard(second)
            current_graph[second].discard(first)

        communities = find_connected_components(current_graph, nodes)
        modularity = calculate_modularity(communities, current_graph, original_degrees, edge_count)
        if modularity > best_modularity:
            best_modularity = modularity
            best_communities = communities

    if best_communities is None:
        best_communities = [[node] for node in nodes]

    best_communities.sort(key=lambda community: (len(community), community[0]))
    with open(community_output, "w") as output:
        for community in best_communities:
            output.write(", ".join("'" + user_id + "'" for user_id in community) + "\n")

    print(f"Duration: {time.time() - start_time}")
    spark_context.stop()
