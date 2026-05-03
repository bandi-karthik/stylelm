# Quick sort , divide and conqure, we take a pivot and put all the smaller ones before it and larger ones after it O(nlogn)

def quick_sort(arr):

    if len(arr)<=1:
        return arr
    else:
        pivot = arr.pop()

        smaller = []
        larger = []

        for i in arr:
            if i<pivot:
                smaller.append(i)
            else:
                larger.append(i)
        
        return quick_sort(smaller) + [pivot] + quick_sort(larger)

final = quick_sort([7,12,9,11,3,1])
print(final)

# Counting sort 

a = [7,12,9,11,3,1]

counts = [0] * (max(a)+1)

for i in a:
    counts[i] = counts[i] +1

arr= []
for j in range(len(counts)):
    for k in range(counts[j]):
        arr.append(j)

print(arr)

# Merge sort , divide everything till it reaches 1 element list and then merge them ater O(nlogn)

def mergesort(arr):

    if len(arr)<=1:
        return arr
    mid = len(arr)//2

    left = arr[:mid]
    right = arr[mid:]

    

    sorted_left = mergesort(left)
    sorted_right = mergesort(right)
    
    i=j=0

    final = []
    while i< len(sorted_left) and j < len(sorted_right):
        if sorted_left[i] < sorted_right[j]:   
            final.append(sorted_left[i])
            i = i+1

        else:
            final.append(sorted_right[j])
            j = j+1

    final.extend(sorted_left[i:])
    final.extend(sorted_right[j:])

    return final

a = [7,12,9,11,3,1]
print(mergesort(a))
