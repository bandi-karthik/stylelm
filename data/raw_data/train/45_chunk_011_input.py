def run_hybrid_predictions(test_pairs, model, usr_feat, bus_feat, checkin_d, g_avg,
                            user_bus_dict, bus_user_dict, bus_user_unique,
                            user_avg_dict, bus_avg_dict):
    x_test = [build_feature_vector(u, b, usr_feat, bus_feat, checkin_d, g_avg) for u, b in test_pairs]
    model_scores = model.predict(x_test)

    results = []
    alpha_thresholds = [(0, 0.05), (5, 0.1), (15, 0.15), (float('inf'), 0.2)]

    for idx, (uid, bid) in enumerate(test_pairs):
        cf_score, n_neighbors = cf_predict(uid, bid, user_bus_dict, bus_user_dict,
                                           bus_user_unique, user_avg_dict, bus_avg_dict, g_avg)
        model_score = max(1.0, min(5.0, float(model_scores[idx])))
        alpha = next(a for thresh, a in alpha_thresholds if n_neighbors < thresh)
        blended = max(1.0, min(5.0, alpha * cf_score + (1 - alpha) * model_score))
        results.append((uid, bid, blended))

    return results


predictions = run_hybrid_predictions(test_pairs, model, usr_feat, bus_feat, checkin_d,
                                     g_avg, user_bus_dict, bus_user_dict, bus_user_unique,
                                     user_avg_dict, bus_avg_dict)
