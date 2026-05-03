if __name__ == "__main__":
    start_time = time.time()
    
    starter = int(sys.argv[1])
    support = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4]
    
    sp = sc(appName='task1')
    
    rdd = sp.textFile(input_file)
    header = rdd.first()
    data = rdd.filter(lambda x:x!=header).map(lambda l:l.split(","))
    
    if starter == 1:
        basket_rdd = data.map(lambda x: (x[0].strip(), x[1].strip())).groupByKey().map(lambda x:list(set(x[1])))
    else:
        basket_rdd = data.map(lambda x: (x[1].strip(), x[0].strip())).groupByKey().map(lambda x:list(set(x[1])))
        
    #caching the data so it wont reload everytime 
    
    basket_rdd.persist()
    total_bask = basket_rdd.count()
