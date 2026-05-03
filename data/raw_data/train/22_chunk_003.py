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
