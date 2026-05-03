# bubble sort : adjacent swaps of the data O(n2)


#a= [ 7,12,9,11,3 ]

a = [3, 7, 9, 11, 12]

for i in range(len(a)-1):
    swapped = False 
    for j in range (len(a)-i-1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
            swapped = True 
    if not swapped:
        print('already sorted')
        break

print(a)

# Selection sort : fnding the min value smaller than the initial value and swap  O(n2)
# for each outer loop index , we find the min value after that in the array and swap with the min index value.

a = [ 7,12,9,11,3,1 ]

for i in range(len(a)-1):
    min_ = i 
    for j in range(i+1, len(a)):
        if a[j] < a[min_]:
            min_ = j
    a[i] , a[min_] = a[min_], a[i]

print(a)

# insertion sort : pick and element in left hand and need to place the all the other elements around it O(n2)
# similar to sorting the cards as we pick

a = [ 7,12,9,11,3,1 ]

for i in range(1,len(a)):


    current = a[i] # 12 

    prv = i-1

    while a[prv] > current and prv>=0:
        a[prv+1] = a[prv]

        prv = prv -1 

    
    a[prv+1] = current

print(a)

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

# Linear search , O(n)

a = [1,4,5,2,6,7,8,5]

for i in range(len(a)):
    if a[i]==5:
        print(i)

# Binary search 

a = [2,4,5,6,8,9,13,15]

def binarysearch(arr, element):

    if not arr:
        return False
    
    mid = len(arr)//2

    if arr[mid] == element:
        return True

    left = arr[:mid]
    right = arr[mid:]

    if element< arr[mid]:
        return binarysearch(arr[:mid],element)
    else:
        return binarysearch(arr[mid+1:],element)


if binarysearch(a,5):
    print('Found')
else:
    print('Not Found')

def bin_search(a,k):

    left = 0 
    right = len(a)-1

    while left <= right :

        mid = (left+right) // 2 

        if a[mid] == k:
            return True

        if a[mid] < k :
            left = mid+1 

        else:
            right = mid -1 

    return -1

a = [-1, 0, 3, 5, 9, 12]
k = 20

print(bin_search(a,k))

# binary search for 2d array which are sorted 

def bin_search(m,k):
    rows = len(m)
    cols = len(m[0])

    left = 0

    right = (rows*cols)-1
    
    while left<=right :
        mid = (left+right)//2

        mid_row = mid // cols
        mid_col = mid % cols 

        mid_ele = m[mid_row][mid_col]
        if mid_ele ==k:
            return True
        if mid_ele < k:
            left = mid+1
        else:
            right = mid-1
    return False
        

matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
matrix=[[1,3]]
target = 3


print(bin_search(matrix,target))

# minimum in rotated sorted array 

def bin_search (m):

    n = len(m)

    left = 0
    right = n - 1

    while left< right:

        mid = (left+right)//2 


        if m[mid] > m[right]:
            left = mid+1 
        else:
            right = mid

    print(m[left]) 

nums = [3, 4, 5, 1, 2]
bin_search(nums)

# timsort (python's inbuilt), it is the combination of both merge sort and the insertion  sort 

arr = [(4, 'A',0), (2, 'B',8), (4, 'C',6)]
arr.sort(key=lambda x:x[2])
print(arr)

# Searching in rotated sorted array

# fidning min , [3,4,5,1,2]

#
## Case 1: Min in Rotated Sorted (Ascending)
def findMin(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]


# finding max 

#
## Case 2: Max in Rotated Sorted (Ascending)
def findMax(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        # Bias mid to the right to avoid infinite loops
        mid = (left + right + 1) // 2
        if nums[mid] >= nums[left]:
            # Mid is in the larger half, so the peak could be here or to the right
            left = mid
        else:
            # Mid is in the smaller half, so the peak must be to the left
            right = mid - 1
    return nums[left]

# Searching in roate reverse-sorted array

# finding min [2,1,5,4,3]

#
## Case 3: Min in Reverse Rotated Sorted (Descending)
def findMinReverse(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < nums[right]:
            # The "break" is in this part, so the min is here or to the left
            right = mid
        else:
            # This part is sorted descendingly, so the min must be to the right
            left = mid + 1
    return nums[left]

# finding max 
#
## Case 4: Max in Reverse Rotated Sorted (Descending)
def findMaxReverse(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            # The peak is in the left half (including mid)
            right = mid
        else:
            # The peak is in the right half
            left = mid + 1
    return nums[left]

# Finding element in rotate array , for desc order roatation change the inquality signs to >

def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        left = 0
        right = n -1 


        while left <= right :

            mid = (left+right) //2 

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left]<=target < nums[mid]:
                    right = mid -1
                else:
                    left = mid +1 

            else:
                if nums[mid] < target <= nums[right]:
                    left = mid +1
                else:
                    right = mid-1

        return -1
