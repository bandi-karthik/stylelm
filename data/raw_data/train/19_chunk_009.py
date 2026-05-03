a = [2, 7,17, 11]
b = [0]*(len(a))

b[0] = a[0]
for i in range(1,len(a)):
    b[i] = b[i-1]+ a[i]

print(b)

# range sume for index 1 to 3 , range sum = prefix_sum[R] = prefix_sum[L-1]
L, R = (1,3)
print(b[R] - b[L-1])

# Count of Subarrays with given sum (no max, min, not fixed size , not longest, smallest)

# formula of prefix_sum finsing the range sum is prefix_sum[R] - prefix_sum[L-1] ( acts at cur -k )
nums = [1,2,3,4]
k = 3


d = {0:[-1]}
cur = 0
cnt = 0
subarray = []

for i in range(len(nums)):
    cur = cur + nums[i]

    missing = cur - k 

    if missing in d:

        for start in d[missing]:
            subarray.append(nums[start+1 : i+1])
            cnt = cnt +1


    d.setdefault(cur,[]).append(i)



print(cnt)
print(subarray)
