a = [2,4,1,0,7,9,10]

b = [0]*len(a)

for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[j]>a[i]:
            b[i] = b[i] + 1

print(b)

d = [(j,i) for i,j in enumerate([2,4,1,0,7,9,10])]

greater_counts = [0]*len(d)
smaller_count = [0]*len(d)


def merge(arr):

    if len(arr)<=1:
        return arr

    mid = len(arr)//2

    left = arr[:mid]
    right = arr[mid:]

    sorted_left = merge(left)
    sorted_right = merge(right)

    i = 0 
    j = 0 

    final = []

    while i <len(sorted_left) and j<len(sorted_right):
        if sorted_left[i][0] < sorted_right[j][0]:  # left are smaller than right , which mean left index count = right occurance  + 1 
            ele = sorted_left[i][1]
            greater_counts[ele] += len(sorted_right) - j
            final.append(sorted_left[i])
            i = i +1

        else:
            final.append(sorted_right[j])
            ele = sorted_right[j][1]
            smaller_count[ele] += len(sorted_left) - i
            j = j +1

    final.extend(sorted_left[i:])
    final.extend(sorted_right[j:])

    return final

merge(d)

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
