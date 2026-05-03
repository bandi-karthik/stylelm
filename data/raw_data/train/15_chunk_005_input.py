if round_index == 4:
    discard_centroids, discard_variances = summarize_clusters(discard_set)
    for compression_id in list(compression_set.keys()):
        compression_centroid = compression_set[compression_id]['SUM'] / compression_set[compression_id]['N']
        best_discard_id = closest_cluster(compression_centroid, discard_centroids, discard_variances, threshold)

        if best_discard_id != -1:
            discard_set[best_discard_id]['N'] += compression_set[compression_id]['N']
            discard_set[best_discard_id]['SUM'] += compression_set[compression_id]['SUM']
            discard_set[best_discard_id]['SUMSQ'] += compression_set[compression_id]['SUMSQ']
            for point_id in compression_set[compression_id]['points']:
                assignments[point_id] = best_discard_id
            del compression_set[compression_id]
            discard_centroids[best_discard_id], discard_variances[best_discard_id] = cluster_centroid_and_variance(discard_set[best_discard_id])

    round_summaries.append((sum(cluster['N'] for cluster in discard_set.values()),
                            len(compression_set),
                            sum(cluster['N'] for cluster in compression_set.values()),
                            len(retained_set)))

for compression_cluster in compression_set.values():
    for point_id in compression_cluster['points']:
        assignments[point_id] = -1

for point_id, _ in retained_set:
    assignments[point_id] = -1

with open(output_file, 'w') as output_file_handle:
    output_file_handle.write('The intermediate results:\n')
    for index, (discard_count, compression_count, compression_points, retained_count) in enumerate(round_summaries, start=1):
        output_file_handle.write(f'Round {index}: {discard_count},{compression_count},{compression_points},{retained_count}\n')

    output_file_handle.write('\n')
    output_file_handle.write('The clustering results:\n')
    for point_id in sorted(assignments.keys()):
        output_file_handle.write(f'{point_id},{assignments[point_id]}\n')

print(f"Duration: {time.time() - start_time}")
