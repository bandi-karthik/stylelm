def predict_test_pairs(spark_context, test_path, model, usr_feat, bus_feat, checkin_d, g_avg):
    test_rdd = spark_context.textFile(test_path)
    header = test_rdd.first()
    test_pairs = (test_rdd
                  .filter(lambda row: row != header)
                  .map(lambda row: row.split(','))
                  .map(lambda cols: (cols[0], cols[1]))
                  .collect())
    x_test = [build_feature_vector(u, b, usr_feat, bus_feat, checkin_d, g_avg)
              for u, b in test_pairs]
    return test_pairs, model.predict(x_test)


test_pairs, model_preds = predict_test_pairs(spark_context, test_file, model, usr_feat, bus_feat, checkin_d, g_avg)
