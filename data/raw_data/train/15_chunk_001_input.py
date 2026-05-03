import sys
import time
import numpy as np
from sklearn.cluster import KMeans


def mahalanobis_distance(point, centroid, variance):
    safe_variance = np.where(variance <= 0, 1e-10, variance)
    difference = point - centroid
    return np.sqrt(np.sum((difference * difference) / safe_variance))


def mahalanobis_distance_batch(points, centroid, variance):
    safe_variance = np.where(variance <= 0, 1e-10, variance)
    difference = points - centroid
    return np.sqrt(np.sum((difference * difference) / safe_variance, axis=1))


def cluster_centroid_and_variance(cluster_stats):
    centroid = cluster_stats['SUM'] / cluster_stats['N']
    variance = cluster_stats['SUMSQ'] / cluster_stats['N'] - centroid * centroid
    return centroid, variance


def inter_cluster_distance(source_cluster, target_cluster):
    source_centroid, _ = cluster_centroid_and_variance(source_cluster)
    target_centroid, target_variance = cluster_centroid_and_variance(target_cluster)
    return mahalanobis_distance(source_centroid, target_centroid, target_variance)


def load_points(input_path):
    point_ids = []
    feature_rows = []
    with open(input_path, 'r') as input_file:
        for line in input_file:
            parts = line.strip().split(',')
            if not parts[0]:
                continue
            point_ids.append(int(parts[0]))
            feature_rows.append([float(value) for value in parts[2:]])
    return np.array(point_ids), np.array(feature_rows)


if __name__ == "__main__":
    start_time = time.time()
    input_file = sys.argv[1]
    number_of_clusters = int(sys.argv[2])
    output_file = sys.argv[3]

    point_ids, data = load_points(input_file)
    total_points = len(data)
    dimension = data.shape[1]
    threshold = 2.0 * np.sqrt(dimension)

    np.random.seed(42)
    shuffled_indexes = np.random.permutation(total_points)
    chunk_size = total_points // 5
