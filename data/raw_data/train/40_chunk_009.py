def freq_items_apriori(part, total_baskets, support):
    baskets = [frozenset(i) for i in part]
    baskets_len = len(baskets)
    inner_support = math.ceil(support * (baskets_len / total_baskets))
    
    if baskets_len ==0:
        return  []
   
    possible_values = []
    d = {}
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
    
    while prev_frequent:
        prev_frequent_set = set(prev_frequent)
        current_values = []
        
        if k==2:
            new_items = sorted(prev_frequent)
            n = len(new_items)
            for i in range(n):
                for j in range(i+1, n):
                    current_values.append((new_items[i],new_items[j]))
        else:
            new_set = set()
            n = len(prev_frequent)
            for i in range(n):
                for j in range(i+1, n):
                    set1, set2 = prev_frequent[i], prev_frequent[j]
                    if set1[:k-2] == set2[:k-2]:
                        new_value = sorted(set(set1) | set(set2))
                        new_value_tup = tuple(new_value)
                        if len(new_value_tup)==k and new_value_tup not in new_set:
                            flag = True 
                            for m in range(k):
                                subset = new_value_tup[:m] + new_value_tup[m+1:]
                                if subset not in prev_frequent_set:
                                    flag = False
                                    break
                            if flag:
                                new_set.add(new_value_tup)
                                current_values.append(new_value_tup)
            current_values.sort()
        
        if len(current_values) == 0:
            break 
        
        values_frozen = {c: frozenset(c) for c in current_values}
        values_cnt = {}
        for b in baskets:
            for c in current_values:
                if values_frozen[c].issubset(b):
                    values_cnt[c] = values_cnt.get(c,0) + 1 
        
        prev_frequent = sorted([c for c, count in values_cnt.items() if count>=inner_support])
        possible_values.extend(prev_frequent)
        k = k+1
        
    return possible_values
