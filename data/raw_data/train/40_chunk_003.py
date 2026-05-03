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
