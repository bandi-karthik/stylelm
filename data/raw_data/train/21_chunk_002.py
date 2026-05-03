greater_counts

smaller_count

from collections import Counter

a = [2,4,1,0,7,9,10,10]
c = Counter(a)

c_sort = sorted(c) 

print(c_sort)
n = len(a)

smaller = {}
greater = {}

start = 0 
for val in c_sort:
    smaller[val] = start 

    greater[val] = n - start - c[val] 

    start = start + c[val]

print(smaller)

print(greater)
