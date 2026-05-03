import heapq
import statistics

# Manual min-heap insertion via bubble-up
def build_min_heap(arr):
    heap = []
    for val in arr:
        heap.append(val)
        idx = len(heap) - 1
        while idx > 0:
            parent = (idx - 1) // 2
            if heap[idx] < heap[parent]:
                heap[idx], heap[parent] = heap[parent], heap[idx]
                idx = parent
            else:
                break
    return heap

# Manual max-heap insertion via bubble-up
def build_max_heap(arr):
    heap = []
    for val in arr:
        heap.append(val)
        idx = len(heap) - 1
        while idx > 0:
            parent = (idx - 1) // 2
            if heap[idx] > heap[parent]:
                heap[idx], heap[parent] = heap[parent], heap[idx]
                idx = parent
            else:
                break
    return heap

a = [5, 3, 8, 1, 4]
print(build_min_heap(a))
print(build_max_heap(a))

# Using heapq with negation for max-heap
def heapq_max_heap(arr):
    heap = []
    for val in arr:
        heapq.heappush(heap, -val)
    return heap

print(heapq_max_heap(a))

# Bubble-down (pop root from min-heap)
def heap_pop_min(heap):
    heap[0], heap[-1] = heap[-1], heap[0]
    heap.pop()
    idx = 0
    while 2 * idx + 1 < len(heap):
        left = 2 * idx + 1
        right = 2 * idx + 2
        smallest = left if right >= len(heap) or heap[left] <= heap[right] else right
        if heap[idx] > heap[smallest]:
            heap[idx], heap[smallest] = heap[smallest], heap[idx]
            idx = smallest
        else:
            break
    return heap

h = [1, 3, 2, 5, 4]
print(heap_pop_min(h))

# Kth largest element using a fixed-size min-heap
def kth_largest(arr, k):
    heap = []
    for val in arr:
        heapq.heappush(heap, val)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]

print(kth_largest([3, 2, 1, 5, 6, 4], 2))

# Kth largest in a stream
class KthLargest:
    def __init__(self, initial, k):
        self.k = k
        self.heap = []
        for val in initial:
            self.add(val)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]

obj = KthLargest([4, 5, 8, 2], 3)
print(obj.add(3))

# Simple median tracker using statistics module
class MedianSimple:
    def __init__(self):
        self.data = []

    def add(self, val):
        heapq.heappush(self.data, val)
        return statistics.median(self.data)

# Optimal median tracker using two heaps
class MedianStream:
    def __init__(self):
        self.lower = []  # max-heap (negated)
        self.upper = []  # min-heap

    def add(self, num):
        heapq.heappush(self.lower, -num)
        heapq.heappush(self.upper, -heapq.heappop(self.lower))
        if len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))
        if len(self.lower) == len(self.upper):
            return (-self.lower[0] + self.upper[0]) / 2
        return -self.lower[0]

ms = MedianStream()
print(ms.add(1))
print(ms.add(2))
print(ms.add(3))

# K closest points to the origin using a max-heap of size k
class Solution:
    def kClosest(self, points, k):
        max_heap = []
        for x, y in points:
            dist = (x ** 2 + y ** 2) ** 0.5
            heapq.heappush(max_heap, (-dist, [x, y]))
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        return [point for _, point in max_heap]

sol = Solution()
print(sol.kClosest([[0, 1], [1, 0]], 2))

# Flatten a distance-to-points dict into a list of distances
d = {3.16: [[1, 3]], 2.83: [[-2, 2], [2, -2]]}
heap_points = []
for dist, pts in d.items():
    heap_points.extend([dist] * len(pts))
print(heap_points)
