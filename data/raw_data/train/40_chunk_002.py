    k = 2
    prev_frequent = sort_ans
    
    while prev_frequent:
        # I will use the set to remove the duplicates
        prev_frequent_set = set(prev_frequent)
        current_values = []
        
        if k==2:
            new_items = []
            for i in prev_frequent:
                new_items.append(i)
            
            new_items = sorted(new_items)
            
            n = len(new_items)
            # will get all the possible pairs of elements which i use as shingles
            for i in range(n):
                for j in range(i+1, n):
                    current_values.append((new_items[i],new_items[j]))
