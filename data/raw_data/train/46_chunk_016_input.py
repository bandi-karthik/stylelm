def load_and_build_edges(spark_context, input_file, threshold):
    rdd = spark_context.textFile(input_file)
    header = rdd.first()
    data = rdd.filter(lambda r: r != header).map(lambda r: r.split(','))
    edges = (data
             .map(lambda row: (row[1], row[0]))
             .groupByKey()
             .flatMap(lambda x: generate_user_pairs(x[1]))
             .reduceByKey(lambda a, b: a + b)
             .filter(lambda x: x[1] >= threshold)
             .map(lambda x: x[0])
             .collect())
    return edges


if __name__ == "__main__":
    start_time = time.time()
    threshold = int(sys.argv[1])
    inp_file, btw_out_file, comm_out_file = sys.argv[2], sys.argv[3], sys.argv[4]
    spark_context = SparkContext(appName='task2')
    spark_context.setLogLevel("ERROR")
    edge_list = load_and_build_edges(spark_context, inp_file, threshold)
