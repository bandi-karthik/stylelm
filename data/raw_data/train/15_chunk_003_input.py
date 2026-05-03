def summarize_clusters(cluster_map):
    centroids = {}
    variances = {}
    for cluster_id, cluster_stats in cluster_map.items():
        centroids[cluster_id], variances[cluster_id] = cluster_centroid_and_variance(cluster_stats)
    return centroids, variances


def add_point_to_cluster(cluster_map, cluster_id, point, point_id=None, assignments=None):
    cluster_map[cluster_id]['N'] += 1
    cluster_map[cluster_id]['SUM'] = cluster_map[cluster_id]['SUM'] + point
    cluster_map[cluster_id]['SUMSQ'] = cluster_map[cluster_id]['SUMSQ'] + point * point
    if 'points' in cluster_map[cluster_id] and point_id is not None:
        cluster_map[cluster_id]['points'].append(point_id)
    if assignments is not None and point_id is not None:
        assignments[point_id] = cluster_id


def closest_cluster(point, centroids, variances, threshold):
    best_cluster_id = -1
    best_distance = threshold
    for cluster_id, centroid in centroids.items():
        distance = mahalanobis_distance(point, centroid, variances[cluster_id])
        if distance < best_distance:
            best_distance = distance
            best_cluster_id = cluster_id
    return best_cluster_id


for round_index in range(1, 5):
    if round_index < 4:
        chunk_indexes = shuffled_indexes[round_index * chunk_size:(round_index + 1) * chunk_size]
    else:
        chunk_indexes = shuffled_indexes[round_index * chunk_size:]

    chunk_points = data[chunk_indexes]
    chunk_point_ids = point_ids[chunk_indexes]
    discard_centroids, discard_variances = summarize_clusters(discard_set)
    compression_centroids, compression_variances = summarize_clusters(compression_set)

    for point_id, point in zip(chunk_point_ids, chunk_points):
        discard_cluster_id = closest_cluster(point, discard_centroids, discard_variances, threshold)
        if discard_cluster_id != -1:
            add_point_to_cluster(discard_set, discard_cluster_id, point, point_id, assignments)
            discard_centroids[discard_cluster_id], discard_variances[discard_cluster_id] = cluster_centroid_and_variance(discard_set[discard_cluster_id])
            continue

        compression_cluster_id = closest_cluster(point, compression_centroids, compression_variances, threshold)
        if compression_cluster_id != -1:
            add_point_to_cluster(compression_set, compression_cluster_id, point, point_id)
            compression_centroids[compression_cluster_id], compression_variances[compression_cluster_id] = cluster_centroid_and_variance(compression_set[compression_cluster_id])
            continue

        retained_set.append((point_id, point))
