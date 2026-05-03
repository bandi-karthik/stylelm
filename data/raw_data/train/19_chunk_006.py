# is used when we need the smallest or the largest array size need to be found for a given condition match
# intialize a start pointer and right pointers moves, whn met the condition we store the lenght and the left pointer shrunks

# smallest subarray , minimum numbers or elements that can make up the given condition

a = [2, 1, 5, 2, 3, 2]
req = 7

cur = 0 

min_lenght = float('inf')

start = 0

array_start = 0
array_end = 0

for end in range(len(a)):
    cur = cur + a[end]

    while cur >= req:
        cur_length = end - start +1 

        if cur_length < min_lenght:

            min_lenght = cur_length
            array_start = start 
            array_end = end 


        cur = cur - a[start]

        start= start+1

print(min_lenght)
print(array_start, array_end)

# Largest subarray , more number of elements that can match the given condition
# if sum breaks the given constrain, the while loop will shrink

req = 7
a = [2, 1, 5, 2, 3, 2]

array_start  =0 
array_end = 0

cur = 0

max_lenght = 0

start = 0

for end in range (len(a)):
    cur = cur + a[end]

    while cur > req:
        cur = cur - a[start]
        start = start +1 

    current_lenght = end-start+1 

    if current_lenght > max_lenght:
        max_lenght = current_lenght
        array_end = end 
        array_start = start

        

print(max_lenght)
print(array_start, array_end)
