if __name__=="__main__":
    start_time = time.time()

    inp_file = sys.argv[1]
    out_file = sys.argv[2]

    sp = SparkContext(appName = 'task1')
    sp.setLogLevel('ERROR')

    rdd = sp.textFile(inp_file)
    header = rdd.first()

    data = rdd.filter(lambda x:x!=header).map(lambda x:x.split(','))

    # mapping each user to a distinct number 
    user_idx = data.map(lambda x:x[0]).distinct().zipWithIndex().collectAsMap()
    new = len(user_idx)

    # removing shuffle with broadcast 
    user_idx_broad = sp.broadcast(user_idx)

    business_user_idx = data.map(lambda x: (x[1], user_idx_broad.value[x[0]])).groupByKey().mapValues().mapValues(lambda x:set(x)).collectAsMap()
