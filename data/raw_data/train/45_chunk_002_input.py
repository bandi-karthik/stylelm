def cf_predict(user_id, business_id, user_bus, bus_user, bus_user_unique,
               user_avg, bus_avg, global_avg, top_k=30):
    user_known = user_id in user_bus
    bus_known = business_id in bus_user

    user_mean = user_avg.get(user_id, global_avg)
    bus_mean = bus_avg.get(business_id, global_avg)
    baseline = user_mean + bus_mean - global_avg

    if not user_known and not bus_known:
        return baseline, 0
    if not user_known:
        return bus_mean, 0
    if not bus_known:
        return user_mean, 0

    target_users = bus_user_unique[business_id]
    target_avg = bus_avg.get(business_id, global_avg)
    neighbors = []

    for neighbor_id, user_rating in user_bus[user_id].items():
        if neighbor_id == business_id or neighbor_id not in bus_user_unique:
            continue
        common = target_users & bus_user_unique[neighbor_id]
        neighbor_avg = bus_avg.get(neighbor_id, global_avg)

        if len(common) < 2:
            if neighbor_avg != 0:
                sim = float(target_avg / neighbor_avg)
                if 0 < sim < 1:
                    neighbors.append((sim, user_rating))
            continue

        sim = pearson_similarity(bus_user[business_id], bus_user[neighbor_id], common, target_avg, neighbor_avg)
        if 0 < sim < 1:
            neighbors.append((sim, user_rating))
        elif sim >= 1:
            neighbors.append((1.0 / sim, user_rating))

    if not neighbors:
        return baseline, 0

    top = sorted(neighbors, key=lambda x: -x[0])[:top_k]
    weighted_sum = sum(s * r for s, r in top)
    weight_total = sum(abs(s) for s, _ in top)

    if weight_total == 0:
        return baseline, 0

    return max(1.0, min(5.0, weighted_sum / weight_total)), len(top)
