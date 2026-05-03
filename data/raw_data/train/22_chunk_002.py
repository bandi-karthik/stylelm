import heapq
a = [3, 2, 1, 5, 6, 4]

k = 2 

min_heap = []

for i in a:
    heapq.heappush(min_heap,i)

    if len(min_heap)>k:
        heapq.heappop(min_heap)

print(min_heap[0])

import heapq 
class KthLargest:

    def __init__(self,initial,k):
        self.k = k
        self.min_heap = []

        for i in initial:
            self.add(i)

    def add(self,ele):

        heapq.heappush(self.min_heap,ele)

        if len(self.min_heap)>self.k:
            heapq.heappop(self.min_heap)

        return self.min_heap[0]

obj = KthLargest([4, 5, 8, 2], 3)
obj.add(3)

import statistics as sts 
class median:

    def __init__(self):
        self.min_heap = []
        self.median = 0

    def add(self,ele):

        heapq.heappush(self.min_heap,ele)
        self.median = sts.median(self.min_heap)

        return self.median

class median_stream:

    def __init__(self):
        self.smaller = []
        self.larger = []

    def add(self,num):

        # add to smaller first ( max_heap , see that when we pop and move to larger , that means we are taking large values)

        heapq.heappush(self.smaller,-num)

        # move the lerger element to larger (min heap)

        heapq.heappush(self.larger, -1* heapq.heappop(self.smaller))

        # check inbalance 

        if len(self.larger) > len(self.smaller):
            heapq.heappush(self.smaller, -1*heapq.heappop(self.larger))

        if len(self.smaller) == len(self.larger):
            return (-1*self.smaller[0]+self.larger[0])/2 
        else:
            return -1*self.smaller[0]

obj = median_stream()

obj.add(1)

obj.add(2)

obj.add(3)
