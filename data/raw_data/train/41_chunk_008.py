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
