def item_based_cf_predict(user_id, business_id, user_bus, bus_user,
                           bus_user_unique, user_avg, bus_avg, global_avg, top_k=30):
    user_known = user_id in user_bus
    bus_known = business_id in bus_user
    baseline = user_avg.get(user_id, global_avg) + bus_avg.get(business_id, global_avg) - global_avg

    if not user_known and not bus_known:
        return baseline
    if not user_known:
        return bus_avg.get(business_id, global_avg)
    if not bus_known:
        return user_avg.get(user_id, global_avg)

    target_users = bus_user_unique[business_id]
    target_avg = bus_avg.get(business_id, global_avg)
    neighbors = []

    for neighbor_bus, user_rating in user_bus[user_id].items():
        if neighbor_bus == business_id or neighbor_bus not in bus_user_unique:
            continue
        common = target_users & bus_user_unique[neighbor_bus]
        neighbor_avg = bus_avg.get(neighbor_bus, global_avg)
        if len(common) < 2:
            if neighbor_avg != 0:
                sim = float(target_avg / neighbor_avg)
                if 0 < sim < 1:
                    neighbors.append((sim, user_rating))
            continue
        sim = pearson_similarity(bus_user[business_id], bus_user[neighbor_bus],
                                 common, target_avg, neighbor_avg)
        if 0 < sim < 1:
            neighbors.append((sim, user_rating))
        elif sim >= 1:
            neighbors.append((1.0 / sim, user_rating))

    if not neighbors:
        return baseline

    top = sorted(neighbors, key=lambda x: -x[0])[:top_k]
    w_sum = sum(s * r for s, r in top)
    w_tot = sum(abs(s) for s, _ in top)
    return baseline if w_tot == 0 else max(1.0, min(5.0, w_sum / w_tot))
