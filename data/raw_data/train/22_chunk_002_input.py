import heapq
import statistics


def kth_largest_value(values, k):
    min_heap = []
    for value in values:
        heapq.heappush(min_heap, value)
        if len(min_heap) > k:
            heapq.heappop(min_heap)
    return min_heap[0]


class KthLargest:
    def __init__(self, initial_values, k):
        self.k = k
        self.heap = []
        for value in initial_values:
            self.add(value)

    def add(self, value):
        heapq.heappush(self.heap, value)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]


class SimpleMedianStream:
    def __init__(self):
        self.values = []

    def add(self, value):
        heapq.heappush(self.values, value)
        return statistics.median(self.values)


class MedianStream:
    def __init__(self):
        self.lower_half = []
        self.upper_half = []

    def add(self, value):
        heapq.heappush(self.lower_half, -value)
        heapq.heappush(self.upper_half, -heapq.heappop(self.lower_half))
        if len(self.upper_half) > len(self.lower_half):
            heapq.heappush(self.lower_half, -heapq.heappop(self.upper_half))

        if len(self.lower_half) == len(self.upper_half):
            return (-self.lower_half[0] + self.upper_half[0]) / 2
        return -self.lower_half[0]


print(kth_largest_value([3, 2, 1, 5, 6, 4], 2))
kth_tracker = KthLargest([4, 5, 8, 2], 3)
kth_tracker.add(3)
median_tracker = MedianStream()
median_tracker.add(1)
median_tracker.add(2)
median_tracker.add(3)
