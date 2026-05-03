    k = 2
    prev_frequent = sort_ans
    
    while prev_frequent:
        # I will use the set to remove the duplicates
        prev_frequent_set = set(prev_frequent)
        current_values = []
        
        if k==2:
            new_items = sorted([x[0] for x in prev_frequent])
            n = len(new_items)
            # will get all the possible pairs of elements which i use as shingles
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
