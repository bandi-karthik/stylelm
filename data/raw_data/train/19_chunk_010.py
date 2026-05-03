# subarray of xor with given sum

arr = [4, 2, 2, 6, 4]
K = 6

d = {0:1}
xor = 0
cnt = 0

for i in range(len(arr)):

    xor = xor ^ arr[i]

    missing = xor^K

    if missing in d:
        cnt = cnt + d[missing]

    d[xor] = d.get(xor,0)+1

print(cnt)

# check if there is an equilibrium where an index exist with all the left elements sum == right elements sum 

arr = [-7, 1, 5, 2, -4, 3, 0]

prefix_sum = [0]*(len(arr))

prefix_sum[0] = arr[0]

for i in range(1,len(arr)):
    prefix_sum[i] = prefix_sum[i-1] + arr[i]

for i in range(len(arr)-1):
    left_sum = prefix_sum[i-1] if i>0 else 0

    right_sum = prefix_sum[-1] - prefix_sum[i]

    if left_sum == right_sum:
        print('exists at index ', i )

# prefix product and sufix product , for product of numbers other then it self.

a = [1,2,3,4]

def prefix_pro(a):
    pref_pro = [1] * (len(a))

    for i in range(1,len(a)):
        pref_pro[i] = pref_pro[i-1] * a[i-1]
    return pref_pro

def sufix_pro(a):
    n= len(a)
    suf_pro = [1] *len(a)

    for i in range(n-2,-1,-1):
        suf_pro[i] = suf_pro[i+1] * a[i+1]

    return suf_pro


pre_pro = prefix_pro(a)
suf_pro = sufix_pro(a)

final = []
for i in range(len(pre_pro)):
    final.append(pre_pro[i]*suf_pro[i])

print(final)
