def load_test_pairs(spark_context, test_path):
    rdd = spark_context.textFile(test_path)
    header = rdd.first()
    return (rdd
            .filter(lambda row: row != header)
            .map(lambda row: row.split(','))
            .map(lambda cols: (cols[0], cols[1]))
            .collect())


def write_predictions(output_path, predictions):
    with open(output_path, 'w') as f:
        f.write("user_id, business_id, prediction\n")
        for user_id, bus_id, pred in predictions:
            f.write(f"{user_id},{bus_id},{pred}\n")


test_pairs = load_test_pairs(spark_context, test)
predictions = [(u, b, predict_rating(u, b, user_bus_dict, bus_user_dict, bus_user_unique,
                                     user_avg_dict, bus_avg_dict, global_ans_avg))
               for u, b in test_pairs]

write_predictions(output, predictions)
end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
