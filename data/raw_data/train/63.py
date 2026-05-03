import sys
import time
import math
from pyspark import SparkContext

def freq_items_apriori(part, total_baskets, support):
    baskets = [frozenset(i) for i in part]
    
    baskets_len = len(baskets)
    inner_support = math.ceil(support * (baskets_len / total_baskets))
    
    if baskets_len ==0:
        return  [] # as no baskets just returning the None in form of empty list
   
    possible_values = []
    
    d = {} # storing item counts in hashmap for quick access
    for b in baskets:
        for i in b:
            d[i] = d.get(i,0)+1
    
    sort_ans = []
    for i,j in d.items():
        if j>=inner_support:
            sort_ans.append((i,))
   
    possible_values.extend(sort_ans)
    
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

def make_date_short(date_str):
    # converting the date into short M/D/YY format for the assignment
    date_str = date_str.strip()
    
    if "-" in date_str and len(date_str)>=8 and date_str[0:4].isdigit():
        # handles YYYY-MM-DD format
        parts = date_str.split("-")
        short = str(int(parts[1])) + "/" + str(int(parts[2])) + "/" + parts[0][2:]
        return short
    
    if "/" in date_str:
        # handles M/D/YYYY or M/D/YY format
        parts = date_str.split("/")
        y = parts[2].strip()
        y_short = y[2:] if len(y)==4 else y
        short = str(int(parts[0])) + "/" + str(int(parts[1])) + "/" + y_short
        return short
    
    return date_str

def clean_line(line):
    # splitting raw ta feng line and extracting the 3 columns we need
    # cols[0] = TRANSACTION_DT, cols[1] = CUSTOMER_ID, cols[5] = PRODUCT_ID
    cols = [x.strip().strip('"') for x in line.split(",")]
    
    date_part = make_date_short(cols[0])
    cust_id = cols[1]
    
    # using int(float()) because product ids can have leading zeros
    # and excel sometimes exports them as floats like "4710199010372.0"
    try:
        prod_id = str(int(float(cols[5])))
    except ValueError:
        prod_id = cols[5]
    
    combined = date_part + "-" + cust_id
    return (combined, prod_id)

def clean_line_preprocessed(line):
    # for files already in DATE-CUSTOMER_ID, PRODUCT_ID format
    cols = [x.strip().strip('"') for x in line.split(",")]
    try:
        prod_id = str(int(float(cols[1])))
    except ValueError:
        prod_id = cols[1]
    return (cols[0], prod_id)

if __name__ == "__main__":
    start_time = time.time()
    
    filter_thresh = int(sys.argv[1])
    support = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4]
    
    sp = SparkContext(appName='task2')
    sp.setLogLevel("ERROR")
    
    rdd = sp.textFile(input_file)
    header = rdd.first()
    
    # checking column count to figure out if raw ta feng or already preprocessed
    header_cols = header.strip().split(",")
    num_cols = len(header_cols)
    
    if num_cols > 2:
        data = rdd.filter(lambda x:x!=header).map(clean_line)
    else:
        data = rdd.filter(lambda x:x!=header).map(clean_line_preprocessed)
    
    # grouping by DATE-CUSTOMER_ID to build baskets of products per customer per day
    # filtering out baskets with less than or equal to filter_thresh items
    basket_rdd = data.groupByKey().map(lambda x:list(set(x[1]))).filter(lambda x: len(x) > filter_thresh)
        
    #caching the data so it wont reload everytime 
    
    basket_rdd.persist()
    total_bask = basket_rdd.count()
    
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