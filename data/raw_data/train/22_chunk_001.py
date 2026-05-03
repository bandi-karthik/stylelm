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
