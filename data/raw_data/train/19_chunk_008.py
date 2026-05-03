# Longest consecutive elements seuence

nums = [100,4,200,1,3,2]
d =  set(nums)
final = 0
for i in d:
    length =1 
    if i-1 not in d:
        while i+length in d:
            length= length +1 

        final = max(final,length)
print(final)

a = [2, 7,17,11]
req = 9 

left = 0
right = len(a)-1 

while left<right:
    cur_sum = a[left] + a[right]
    if cur_sum == req:
        print('found at ', (left, right))
        break 
    if cur_sum > req :
        right = right -1 

    else :
        left = left + 1

a = [2, 7,17, 11]
req = 9 

d = {}

for i in range(len(a)):
    missing = req - a[i] 
    if missing in d:
        print(d[missing],i)
    else : d[a[i]]=i
