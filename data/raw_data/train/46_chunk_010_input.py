def write_communities(output_path, communities, fallback_nodes=None):
    if communities is None:
        communities = [[node] for node in fallback_nodes]
    sorted_communities = sorted(communities, key=lambda c: (len(c), c[0]))
    with open(output_path, 'w') as f:
        for community in sorted_communities:
            line = ', '.join(f"'{uid}'" for uid in community)
            f.write(line + '\n')


write_communities(comm_out_file, best_comm, fallback_nodes=nodes)
end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
