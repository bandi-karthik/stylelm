def save_betweenness_scores(scores, output_path):
    ranked = sorted(scores.items(), key=lambda x: (-x[1], x[0]))
    with open(output_path, 'w') as f:
        for (u, v), score in ranked:
            f.write(f"('{u}', '{v}'),{round(score, 5)}\n")


betweenness = compute_betweenness_spark(spark_context, graph, nodes)
save_betweenness_scores(betweenness, btw_out_file)

working_graph = {n: set(nb) for n, nb in graph.items()}
best_modularity = -1.0
best_communities = None
