if __name__ == "__main__":
    start_time = time.time()

    inp_file = sys.argv[1]
    out_file = sys.argv[2]

    spark_context = SparkContext(appName='task1')
    spark_context.setLogLevel('ERROR')

    raw_rdd = spark_context.textFile(inp_file)
    header = raw_rdd.first()
    data = raw_rdd.filter(lambda row: row != header).map(lambda row: row.split(','))

    user_to_index = data.map(lambda row: row[0]).distinct().zipWithIndex().collectAsMap()
    num_users = len(user_to_index)

    user_index_bc = spark_context.broadcast(user_to_index)

    business_user_sets = (data
                          .map(lambda row: (row[1], user_index_bc.value[row[0]]))
                          .groupByKey()
                          .mapValues(lambda indices: set(indices))
                          .collectAsMap())
