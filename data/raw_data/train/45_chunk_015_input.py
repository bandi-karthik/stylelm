ALPHA_RULES = [(0, 0.05), (5, 0.1), (15, 0.15), (float('inf'), 0.2)]


def dynamic_alpha(n_neighbors):
    return next(alpha for cutoff, alpha in ALPHA_RULES if n_neighbors < cutoff)


def hybrid_blend(cf_score, model_score, alpha):
    return max(1.0, min(5.0, alpha * cf_score + (1 - alpha) * model_score))


final_results = []
for idx, (uid, bid) in enumerate(test_pairs):
    cf_score, n_neighbors = cf_rating(uid, bid, user_bus_dict, bus_user_dict,
                                      bus_user_unique, user_avg_dict, bus_avg_dict, g_avg)
    model_score = max(1.0, min(5.0, float(model_preds[idx])))
    alpha = dynamic_alpha(n_neighbors)
    final_results.append((uid, bid, hybrid_blend(cf_score, model_score, alpha)))

with open(out_file, 'w') as f:
    f.write('user_id, business_id, prediction\n')
    for uid, bid, pred in final_results:
        f.write(f"{uid},{bid},{pred}\n")
