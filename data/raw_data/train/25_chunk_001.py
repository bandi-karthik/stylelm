# bubble sort : adjacent swaps of the data O(n2)


#a= [ 7,12,9,11,3 ]

a = [3, 7, 9, 11, 12]

for i in range(len(a)-1):
    swapped = False 
    for j in range (len(a)-i-1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
            swapped = True 
    if not swapped:
        print('already sorted')
        break

print(a)

# Selection sort : fnding the min value smaller than the initial value and swap  O(n2)
# for each outer loop index , we find the min value after that in the array and swap with the min index value.

a = [ 7,12,9,11,3,1 ]

for i in range(len(a)-1):
    min_ = i 
    for j in range(i+1, len(a)):
        if a[j] < a[min_]:
            min_ = j
    a[i] , a[min_] = a[min_], a[i]

print(a)

# insertion sort : pick and element in left hand and need to place the all the other elements around it O(n2)
# similar to sorting the cards as we pick

a = [ 7,12,9,11,3,1 ]

for i in range(1,len(a)):


    current = a[i] # 12 

    prv = i-1

    while a[prv] > current and prv>=0:
        a[prv+1] = a[prv]

        prv = prv -1 

    
    a[prv+1] = current

print(a)
