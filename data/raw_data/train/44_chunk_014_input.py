def predict_and_clip(model, feature_matrix, low=1.0, high=5.0):
    return [max(low, min(high, float(p))) for p in model.predict(feature_matrix)]


x_test = [build_feature_vector(u, b, usr_features, bus_features, checkin_d,
                               tip_bus_d, tip_usr_d, photo_d,
                               train_user_avg, train_bus_avg, g_avg)
          for u, b in test_pairs]

clipped_preds = predict_and_clip(model, x_test)

with open(out_file, 'w') as f:
    f.write("user_id, business_id, prediction\n")
    for (uid, bid), pred in zip(test_pairs, clipped_preds):
        f.write(f"{uid},{bid},{pred}\n")
