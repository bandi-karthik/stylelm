def output(itemsets):
    sorted_elements = sorted(itemsets, key = lambda x: (len(x),x))
    group = {}
    for i in sorted_elements:
        cur_len = len(i)
        if cur_len not in group:
            group[cur_len] = []
        if cur_len ==1:
            new_value = f"('{i[0]}')"
        else:
            new_value = str(i)
        group[cur_len].append(new_value)
    final_ans = []
    for s in group:
        same_size = ','.join(group[s]) # picking the same length elements an joiningthem together as this becoems the new value 
        final_ans.append(same_size)
    return "\n\n".join(final_ans)

    values_final = output(distinct_values)
    frequent_final = output(frequent_itemsets)
    
    with open(output_file,'w') as f:
        f.write("Candidates:\n")
        f.write(values_final+"\n\n")
        f.write("Frequent Itemsets:\n")
        f.write(frequent_final)
