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
