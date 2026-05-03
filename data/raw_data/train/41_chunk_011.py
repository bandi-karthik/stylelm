    basket_rdd = data.groupByKey().map(lambda x:list(set(x[1]))).filter(lambda x: len(x) > filter_thresh)
        
    #caching the data so it wont reload everytime 
    basket_rdd.persist()
    total_bask = basket_rdd.count()
    
    values_rdd = basket_rdd.mapPartitions(lambda p:freq_items_apriori(p, total_bask, support))
    distinct_values = list(set(values_rdd.distinct().collect()))
