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
