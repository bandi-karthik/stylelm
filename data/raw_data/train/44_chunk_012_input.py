def score_test_set(spark_context, test_path, model, usr_feat, bus_feat,
                   checkin_d, tip_bus_d, tip_usr_d, photo_d, u_avg, b_avg, g_avg):
    rdd = spark_context.textFile(test_path)
    header = rdd.first()
    pairs = (rdd.filter(lambda r: r != header)
               .map(lambda r: r.split(','))
               .map(lambda c: (c[0], c[1]))
               .collect())
    features = [build_feature_vector(u, b, usr_feat, bus_feat, checkin_d,
                                     tip_bus_d, tip_usr_d, photo_d, u_avg, b_avg, g_avg)
                for u, b in pairs]
    raw_preds = model.predict(features)
    return pairs, raw_preds


def save_xgb_predictions(output_path, pairs, raw_preds):
    with open(output_path, 'w') as f:
        f.write("user_id, business_id, prediction\n")
        for (uid, bid), pred in zip(pairs, raw_preds):
            f.write(f"{uid},{bid},{max(1.0, min(5.0, float(pred)))}\n")


test_pairs, predicted = score_test_set(spark_context, test_file, model,
                                        usr_features, bus_features, checkin_d,
                                        tip_bus_d, tip_usr_d, photo_d,
                                        train_user_avg, train_bus_avg, g_avg)
save_xgb_predictions(out_file, test_pairs, predicted)
end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
