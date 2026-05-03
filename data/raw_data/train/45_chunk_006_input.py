def compute_averages(rating_dict):
    return {entity: sum(ratings.values()) / len(ratings)
            for entity, ratings in rating_dict.items()}


def get_unique_user_sets(bus_user_dict):
    return {bus_id: set(users.keys()) for bus_id, users in bus_user_dict.items()}


def get_global_average(train_rdd):
    total, count = train_rdd.map(lambda x: (x[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    return total / count


user_avg_dict = compute_averages(user_bus_dict)
bus_avg_dict = compute_averages(bus_user_dict)
bus_user_unique = get_unique_user_sets(bus_user_dict)
g_avg = get_global_average(data_train)
