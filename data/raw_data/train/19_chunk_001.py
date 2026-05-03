# Idea : when the sum of elements is < 0 , we update the cu sum to 0 , if greater than the max_sum we update the max_sum to cur_sum

# Kaydanes algorithm
# maximum contigous subarray 

a = [8, -1, 3, 4]

cur_sum = 0
max_sum = a[0]

L = 0 
L_index = 0 
R_index = 0

for r in range(len(a)):

    cur_sum = cur_sum + a[r]

    if cur_sum>max_sum:
        max_sum = cur_sum
        L_index , R_index = L,r 

    if cur_sum<0:
        cur_sum=0
        L=r+1
  

print('Maximum sum of contiguos sub array is',max_sum)
print('subarray is', a[L_index:R_index+1])

# Kaydanes algorithm
# minimum contigous subarray 

a = [8, -1, 3, 4]

cur_sum = 1
min_sum = a[0]

L = 0
start = 0
end = 0

for r in range(len(a)):
    cur_sum = cur_sum+ a[r]

    if cur_sum<min_sum:
        min_sum = cur_sum
        start, end = L, r 

    if cur_sum>0:
        cur_sum=0
        L = r+1

print('Minimum sum of contiguos sub array is',min_sum)
print('subarray is', a[start:end+1])

# Kaydanes algorithm
# circular subarray sum

total_sum = sum(a)

circular_sum = total_sum - min_sum

if total_sum == min_sum:
    print(a[L_index:R_index])

if max_sum > circular_sum: # circular cannot be formed as subarray does not wrap around
    print(a[L_index:R_index+1])
else:
    print(a[0:start] + a[end+1:])
