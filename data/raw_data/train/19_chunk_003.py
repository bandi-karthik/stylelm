# different from kadanes , because here we will be asked to find the maximum sum of subarray of a GIVEN SIZE, where as kadanes is of any size possible

# Idea : slide through array by the given size , when we leave one element we remove that from the sum and the new entered one we add it to the sum.

# max sum of subarray / suum of subarray of fixed size , equals to given sum

arr = [2, 1, 5, 1, 3, 2]
k = 3 # given fixed size of subarray

if len(arr) >=k:
    cur_sum = 0
    max_sum = 0

    

    for i in range(k):
        cur_sum = cur_sum + arr[i]

    if cur_sum == 7:
        print('found')

    max_sum = cur_sum 

    for j in range(k,len(arr)):

        cur_sum = cur_sum + arr[j] - arr[j-k]

        if cur_sum > max_sum :
            max_sum = cur_sum 
        
        if cur_sum == 7:
            print('found')
            print('array is ', arr[j-k+1:j+1])


print(max_sum)
