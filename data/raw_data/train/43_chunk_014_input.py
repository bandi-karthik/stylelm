def build_neighbor_list(user_id, business_id, user_bus, bus_user,
                         bus_user_unique, bus_avg, global_avg):
    target_users = bus_user_unique[business_id]
    target_avg = bus_avg.get(business_id, global_avg)
    neighbors = []
    for nb_bus, rating in user_bus[user_id].items():
        if nb_bus == business_id or nb_bus not in bus_user_unique:
            continue
        common = target_users & bus_user_unique[nb_bus]
        nb_avg = bus_avg.get(nb_bus, global_avg)
        if len(common) < 2:
            if nb_avg:
                sim = float(target_avg / nb_avg)
                if 0 < sim < 1:
                    neighbors.append((sim, rating))
            continue
        sim = pearson_similarity(bus_user[business_id], bus_user[nb_bus], common, target_avg, nb_avg)
        if 0 < sim < 1:
            neighbors.append((sim, rating))
        elif sim >= 1:
            neighbors.append((1.0 / sim, rating))
    return neighbors
