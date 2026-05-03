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
