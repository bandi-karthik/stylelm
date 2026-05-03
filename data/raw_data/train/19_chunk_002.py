# maximum subarray sum in a 2d array using kadanes algo

def maxsubarray(arr):
    cur_sum = 0
    max_sum = float('-inf')

    L = 0
    start = 0
    end = 0

    for r in range(len(arr)):

        cur_sum = cur_sum + arr[r]

        if cur_sum>max_sum :
            max_sum = cur_sum
            start, end = L,r 

        if cur_sum < 0:
            cur_sum = 0
            L = r+1
    return max_sum, start, end

a = [
    [1, 2, -1, -4, -20],
    [-8, -3, 4, 2, 1],
    [3, 8, 10, 1, 3],
    [-4, -1, 1, 7, -6]
]

rows = len(a)
cols = len(a[0])

max_2dsum = float('-inf')

e1, e2, e3, e4 = 0,0,0,0

for left in range(cols):
    temp = [0]* rows
    for right in range(left,cols):
        for i in range(rows):
            temp[i] = temp[i] + a[i][right]
    
        max_1dsum, start, end = maxsubarray(temp)
        if max_1dsum > max_2dsum:
            max_2dsum = max_1dsum
            e1, e2 = start,end 
            e3 , e4 = left, right 
 


print(max_2dsum)

for t in range(e1, e2+1):
    print(a[t][e3:e4+1])

# product subarray 

a = [8, -1, 3, 4]


min_pro = a[0]
max_pro = a[0]
final = a[0]

for i in range(1,len(a)):

   cur = a[i]

   temp_max = max(cur, cur*min_pro, cur*max_pro)
   min_pro = min(cur, cur*min_pro, cur*max_pro)

   max_pro = temp_max

   final = max(final, max_pro) # for min we just ad min and min_pro

print('final_product is =', final)
