        current_new_val_len = len(current_values)
        if current_new_val_len == 0:
            break 
        
        values_frozen = {}
        for c in current_values:
            values_frozen[c] = frozenset(c)
        
        values_cnt = {}
        
        for b in baskets:
            for c in current_values:
                if values_frozen[c].issubset(b):
                    values_cnt[c] = values_cnt.get(c,0) + 1 
        
        prev_frequent = []
        for c, count in values_cnt.items():
            if count>=inner_support:
                prev_frequent.append(c)
        
        prev_frequent = sorted(prev_frequent)
        
        possible_values.extend(prev_frequent)
        k = k+1
        
    return possible_values
