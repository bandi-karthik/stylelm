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
