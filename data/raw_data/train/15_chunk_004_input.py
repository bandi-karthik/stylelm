if len(retained_set) >= large_k:
    retained_points = np.array([point for _, point in retained_set])
    retained_ids = np.array([point_id for point_id, _ in retained_set])
    retained_kmeans = KMeans(n_clusters=large_k, random_state=42, n_init=3).fit(retained_points)
    retained_labels = retained_kmeans.labels_

    new_retained_set = []
    for cluster_id in range(large_k):
        member_indexes = np.where(retained_labels == cluster_id)[0]
        if len(member_indexes) == 1:
            member_index = member_indexes[0]
            new_retained_set.append((retained_ids[member_index], retained_points[member_index]))
        elif len(member_indexes) > 1:
            member_points = retained_points[member_indexes]
            compression_set[next_compression_id] = {
                'N': len(member_points),
                'SUM': np.sum(member_points, axis=0),
                'SUMSQ': np.sum(member_points * member_points, axis=0),
                'points': [retained_ids[index] for index in member_indexes],
            }
            next_compression_id += 1
    retained_set = new_retained_set

merged = True
while merged and len(compression_set) > 1:
    merged = False
    compression_ids = list(compression_set.keys())
    for left_index in range(len(compression_ids)):
        if merged:
            break
        for right_index in range(left_index + 1, len(compression_ids)):
            left_id = compression_ids[left_index]
            right_id = compression_ids[right_index]
            if left_id not in compression_set or right_id not in compression_set:
                continue

            forward_distance = inter_cluster_distance(compression_set[left_id], compression_set[right_id])
            reverse_distance = inter_cluster_distance(compression_set[right_id], compression_set[left_id])
            if min(forward_distance, reverse_distance) < threshold:
                compression_set[left_id]['N'] += compression_set[right_id]['N']
                compression_set[left_id]['SUM'] += compression_set[right_id]['SUM']
                compression_set[left_id]['SUMSQ'] += compression_set[right_id]['SUMSQ']
                compression_set[left_id]['points'].extend(compression_set[right_id]['points'])
                del compression_set[right_id]
                merged = True
                break
