def write_betweenness(output_path, betweenness_scores):
    sorted_scores = sorted(betweenness_scores.items(), key=lambda x: (-x[1], x[0]))
    with open(output_path, 'w') as f:
        for (u, v), score in sorted_scores:
            f.write(f"('{u}', '{v}'),{round(score, 5)}\n")


betweenness = compute_betweenness_spark(spark_context, graph, nodes)
write_betweenness(btw_out_file, betweenness)
