def pearson_corr(ratings_a, ratings_b, shared, mean_a, mean_b):
    if len(shared) < 2:
        return 0.0
    num = sum((ratings_a[u] - mean_a) * (ratings_b[u] - mean_b) for u in shared)
    d_a = sum((ratings_a[u] - mean_a) ** 2 for u in shared)
    d_b = sum((ratings_b[u] - mean_b) ** 2 for u in shared)
    return 0.0 if d_a == 0 or d_b == 0 else num / ((d_a ** 0.5) * (d_b ** 0.5))


def cold_start_fallback(user_id, business_id, user_avg, bus_avg, global_avg):
    user_known = user_id in user_avg
    bus_known = business_id in bus_avg
    if not user_known and not bus_known:
        return user_avg.get(user_id, global_avg) + bus_avg.get(business_id, global_avg) - global_avg, False
    if not user_known:
        return bus_avg[business_id], False
    if not bus_known:
        return user_avg[user_id], False
    return None, True
