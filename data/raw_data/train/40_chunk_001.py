def freq_items_apriori(part, total_baskets, support):
    baskets = [frozenset(i) for i in part]
    
    baskets_len = len(baskets)
    inner_support = math.ceil(support * (baskets_len / total_baskets))
    
    if baskets_len ==0:
        return  [] # as no baskets just returning the None in form of empty list
   
    possible_values = []
    
    d = {} # storing item counts in hashmap for quick access
    for b in baskets:
        for i in baskets:
            d[i] = d.get(i,0)+1
    
    sort_ans = []
    for i,j in d.items():
        if j>=inner_support:
            sort_ans.append((i,))
   
    possible_values.extend(sort_ans)
