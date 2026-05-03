    d = {} # storing item counts in hashmap for quick access
    for b in baskets:
        for i in baskets:
            d[i] = d.get(i,0)+1
    
    sort_ans = []
    for i,j in d.items():
        if j>=inner_support:
            sort_ans.append((i,))
   
    possible_values.extend(sort_ans)
    k = 2
    prev_frequent = sort_ans
