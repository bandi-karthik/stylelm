def build_stat_dicts(user_bus_dict, bus_user_dict, train_rdd):
    user_avg = {u: sum(r.values()) / len(r) for u, r in user_bus_dict.items()}
    bus_avg = {b: sum(r.values()) / len(r) for b, r in bus_user_dict.items()}
    bus_unique = {b: set(u_map.keys()) for b, u_map in bus_user_dict.items()}
    total, count = train_rdd.map(lambda x: (x[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    return user_avg, bus_avg, bus_unique, total / count


user_avg_dict, bus_avg_dict, bus_user_unique, g_avg = build_stat_dicts(user_bus_dict, bus_user_dict, data_train)
