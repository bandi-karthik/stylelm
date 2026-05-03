# min sum of subarray of fixed size 

a = [2, 1, 5, 1, 3, 2]
k = 3 

if len(a)>=k:

    cur_sum = 0
    min_sum = 0

    for i in range(k):
        cur_sum += a[i]

    min_sum = cur_sum

    for j in range(k,len(a)):

        cur_sum = cur_sum - a[j-k] + a[j]

        if cur_sum< min_sum :
            min_sum = cur_sum

print(min_sum)

# product of subarray of fixed size 

a = [2, 1, 5, 1, 3, 2]
k = 3 

if len(a)>=k:

    cur = 1
    max_pro = 0

    for i in range(k):
        cur = cur * a[i]

    max_pro = cur

    for j in range(k,len(a)):

        cur = cur // a[j-k] * a[j]

        if cur>max_pro:
            max_pro = cur


    print(max_pro)
