def get_alpha(n_neighbors):
    if n_neighbors == 0:
        return 0.05
    elif n_neighbors < 5:
        return 0.1
    elif n_neighbors < 15:
        return 0.15
    return 0.2


def blend_predictions(cf_pred, model_pred, alpha):
    blended = alpha * cf_pred + (1 - alpha) * model_pred
    return max(1.0, min(5.0, blended))


predictions = []
for idx, (uid, bid) in enumerate(test_pairs):
    cf_pred, cf_neighbors = cf_predict(uid, bid, user_bus_dict, bus_user_dict,
                                       bus_user_unique, user_avg_dict, bus_avg_dict, g_avg)
    model_pred = max(1.0, min(5.0, float(model_preds[idx])))
    alpha = get_alpha(cf_neighbors)
    final_pred = blend_predictions(cf_pred, model_pred, alpha)
    predictions.append((uid, bid, final_pred))

with open(out_file, 'w') as f:
    f.write('user_id, business_id, prediction\n')
    for user_id, bus_id, pred in predictions:
        f.write(f"{user_id},{bus_id},{pred}\n")

end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
