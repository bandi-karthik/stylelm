def predict_and_save(spark_context, test_path, output_path,
                     user_bus, bus_user, bus_user_unique,
                     user_avg, bus_avg, global_avg):
    test_rdd = spark_context.textFile(test_path)
    header = test_rdd.first()
    pairs = (test_rdd
             .filter(lambda r: r != header)
             .map(lambda r: r.split(','))
             .map(lambda c: (c[0], c[1]))
             .collect())
    results = [(u, b, predict_rating(u, b, user_bus, bus_user, bus_user_unique,
                                     user_avg, bus_avg, global_avg))
               for u, b in pairs]
    with open(output_path, 'w') as f:
        f.write("user_id, business_id, prediction\n")
        for uid, bid, pred in results:
            f.write(f"{uid},{bid},{pred}\n")


predict_and_save(spark_context, test, output,
                 user_bus_dict, bus_user_dict, bus_user_unique,
                 user_avg_dict, bus_avg_dict, global_ans_avg)
end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
