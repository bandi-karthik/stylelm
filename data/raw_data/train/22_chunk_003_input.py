import heapq


class Solution:
    def kClosest(self, points, k):
        closest_points = []
        for x_coordinate, y_coordinate in points:
            distance = (x_coordinate ** 2 + y_coordinate ** 2) ** 0.5
            heapq.heappush(closest_points, (-distance, [x_coordinate, y_coordinate]))
            if len(closest_points) > k:
                heapq.heappop(closest_points)
        return [point for _, point in closest_points]


def expand_distance_buckets(distance_map):
    expanded_distances = []
    for distance, points in distance_map.items():
        expanded_distances.extend([distance] * len(points))
    return expanded_distances


solver = Solution()
solver.kClosest([[0, 1], [1, 0]], 2)
point_map = {2.0: [0, 2], 1.0: [1, 0]}
point_pairs = [(point, distance) for distance, point in point_map.items()]
distance_buckets = {3.1622776601683795: [[1, 3]], 2.8284271247461903: [[-2, 2], [2, -2]]}
heap_points = expand_distance_buckets(distance_buckets)
