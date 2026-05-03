a = [5, 3, 8, 1, 4]

min_heap = []

for i in a:

    min_heap.append(i)

    current_index = len(min_heap)-1

    while current_index>0:
        parent_index = (current_index-1)//2

        if min_heap[current_index] <= min_heap[parent_index]:
            min_heap[parent_index], min_heap[current_index] = min_heap[current_index],min_heap[parent_index]

            current_index = parent_index

        else:
            break 
print(min_heap)

a = [5, 3, 8, 1, 4]

max_heap = []

for i in a:

    max_heap.append(i)

    current_index = len(max_heap)-1

    while current_index>0:
        parent_index = (current_index-1)//2

        if max_heap[current_index] >= max_heap[parent_index]:
            max_heap[parent_index], max_heap[current_index] = max_heap[current_index],max_heap[parent_index]

            current_index = parent_index

        else:
            break 
print(max_heap)

import heapq

a = [5, 3, 8, 1, 4]

min_heap = []

for i in a:
    heapq.heappush(min_heap,-i)

print(min_heap)

a = [1, 3, 2, 5, 4] 

a[0], a[len(a)-1] = a[len(a)-1], a[0]
a.pop()

# [4,3,2,5]

index = 0

while (2*index+1) < len(a):
    # [3, 4, 2, 5]

    left_child = 2*index+1 
    right_child = 2*index+2 

    if right_child<len(a) and a[left_child] < a[right_child]:
        min_child = left_child
    else:
        min_child = right_child

    if a[index] > a[min_child]:
        a[index], a[min_child] = a[min_child],a[index]


        index = min_child 

    else:
        break 


print(a)

# this for min heap bubble down, if it is a max heap we take the bigger element and swap if the root is smaller than that element.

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

class Solution:
    def kClosest(self, points , k):
        
        max_heap = []
        import heapq
         
        for i,j in points:

            dist = (i**2 + j**2)**0.5 

            heapq.heappush(max_heap, (-dist,[i,j]))

            if len(max_heap)>k:
                heapq.heappop(max_heap)

        return [j for i,j in max_heap]

obj = Solution()

obj.kClosest([[0,1],[1,0]],2)

a = {2.0: [0, 2], 1.0: [1, 0]}

b = [(value,key) for key,value in a.items()]

d = {3.1622776601683795: [[1, 3]], 2.8284271247461903: [[-2, 2], [2, -2]]}
heap_points = []

for i,j in d.items():
    heap_points.extend([i]*len(j))

print(heap_points)
