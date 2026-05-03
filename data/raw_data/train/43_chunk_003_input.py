def compute_neighbor_similarities(user_id, business_id, user_bus, bus_user, bus_user_unique, bus_avg, global_avg):
    rated_businesses = user_bus[user_id]
    target_users = bus_user_unique[business_id]
    target_avg = bus_avg.get(business_id, global_avg)
    neighbors = []

    for neighbor_id, user_rating in rated_businesses.items():
        if neighbor_id == business_id or neighbor_id not in bus_user_unique:
            continue

        common_users = target_users & bus_user_unique[neighbor_id]
        neighbor_avg = bus_avg.get(neighbor_id, global_avg)

        if len(common_users) < 2:
            if neighbor_avg != 0:
                sim = float(target_avg / neighbor_avg)
                if 0 < sim < 1:
                    neighbors.append((sim, user_rating))
            continue

        sim = pearson_similarity(bus_user[business_id], bus_user[neighbor_id], common_users, target_avg, neighbor_avg)
        if 0 < sim < 1:
            neighbors.append((sim, user_rating))
        elif sim >= 1:
            neighbors.append((1.0 / sim, user_rating))

    return neighbors
