initial_indexes = shuffled_indexes[:chunk_size]
initial_points = data[initial_indexes]
initial_point_ids = point_ids[initial_indexes]
large_k = 5 * number_of_clusters

first_kmeans = KMeans(n_clusters=large_k, random_state=42, n_init=3).fit(initial_points)
first_labels = first_kmeans.labels_

retained_set = []
remaining_mask = np.ones(len(initial_points), dtype=bool)
for cluster_id in range(large_k):
    member_indexes = np.where(first_labels == cluster_id)[0]
    if len(member_indexes) == 1:
        member_index = member_indexes[0]
        retained_set.append((initial_point_ids[member_index], initial_points[member_index]))
        remaining_mask[member_index] = False

filtered_points = initial_points[remaining_mask]
filtered_point_ids = initial_point_ids[remaining_mask]

second_kmeans = KMeans(n_clusters=number_of_clusters, random_state=42, n_init=3).fit(filtered_points)
second_labels = second_kmeans.labels_

discard_set = {}
assignments = {}
for cluster_id in range(number_of_clusters):
    member_indexes = np.where(second_labels == cluster_id)[0]
    if len(member_indexes) == 0:
        continue

    member_points = filtered_points[member_indexes]
    discard_set[cluster_id] = {
        'N': len(member_points),
        'SUM': np.sum(member_points, axis=0),
        'SUMSQ': np.sum(member_points * member_points, axis=0),
    }
    for member_index in member_indexes:
        assignments[filtered_point_ids[member_index]] = cluster_id

compression_set = {}
next_compression_id = 0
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

round_summaries = [(sum(cluster['N'] for cluster in discard_set.values()),
                    len(compression_set),
                    sum(cluster['N'] for cluster in compression_set.values()),
                    len(retained_set))]
