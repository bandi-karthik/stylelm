# anagram of a small string within a large string / string matches count of given string in a large string.

from collections import Counter
a = 'anagram'
b = 'ana'

k = len(b)

if len(a)>= k:
    cur = ''
    cnt = 0

    for i in range(k):
        cur = cur + a[i]

    if Counter(b) == Counter(cur):
        print(cur)
        cnt = cnt+1

    for j in range(k,len(a)):

        cur = cur[1:] + a[j]

        if Counter(cur) == Counter(b):
            print(cur)
            cnt = cnt+1

    print(cnt)

# distinct elements in each array of given size

a = [1,2,2,3,4,5,6,8,7,9]
k = 3
d = {}
res = []
max_ln = 0
for i in range(k):
    d[a[i]] = d.get(a[i],0) +1

res.append(len(d))

for j in range(k,len(a)):

    d[a[j-k]] = d.get(a[j-k],0) -1 
    if d[a[j-k]] == 0:
        del d[a[j-k]]
    
    d[a[j]] = d.get(a[j],0)+1

    res.append(len(d))

print(res)
