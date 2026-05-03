    values_rdd = basket_rdd.mapPartitions(lambda p:freq_items_apriori(p, total_bask, support))
    distinct_values = list(set(values_rdd.distinct().collect()))
    
    frozen_hashmap = {}
    for c in distinct_values:
        frozen_hashmap[c] = frozenset(c)
    
    # will assing the smaller bulk data to the largeer data
    # this helps unneccesary sorting of the hefty data so the join works and itwill be fast
    
    values_broad = sp.broadcast(distinct_values)
    frozen_hashmap_broad = sp.broadcast(frozen_hashmap)
    
    def count_global(part_iter):
        partition_baskets = list(part_iter)
        inner_counts = {}
        
        valid_values = values_broad.value
        frozen_map = frozen_hashmap_broad.value
        
        for b in partition_baskets:
            basket_frozen = frozenset(b)
            for c in valid_values:
                if frozen_map[c].issubset(basket_frozen):
                    inner_counts[c] = inner_counts.get(c,0)+1
        
        return inner_counts.items()
    
    global_counts = basket_rdd.mapPartitions(count_global)
    frequent_itemsets = global_counts.reduceByKey(lambda i,j:i+j).filter(lambda x:x[1]>=support).map(lambda x:x[0]).collect()
    
    values_final = output(distinct_values)
    frequent_final = output(frequent_itemsets)
    
    with open(output_file,'w') as f:
        f.write("Candidates:\n")
        f.write(values_final+"\n\n")
        f.write("Frequent Itemsets:\n")
        f.write(frequent_final)
                
    end_time = time.time()

    print(f"Duration: {end_time-start_time}")
    sp.stop()
