# container with max water
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

left = 0 
right = len(height) -1 
max_container = 0
while left < right :

    diff = right - left  # 8 

    h = min(height[left],height[right]) # 1

    max_container = max(max_container,diff*h) # 1*8

    if height[left] < height[right]: # there might be a bigger left which can give more area, so we increment left

        left = left +1 
    else:

        right = right -1  # there might be a biger right than left , so to check that we decrement right 

    
print(max_container)

nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

left = 0
right = len(nums) -1 

while left <= right: # 0, 6

    mid = (left+right) //2  # 3

    if nums[mid] == target:
        print(mid)

    if nums[left] <= nums[mid]:

        if nums[left] <= target < nums[mid]:
            right = mid -1
        else:
            left = mid +1 
    else:
        if nums[mid] < target <= nums[right]:
            left = mid+1
        else:
            right = mid -1
