def compute_avg_dict(rating_dict):
    return {entity_id: sum(ratings.values()) / len(ratings)
            for entity_id, ratings in rating_dict.items()}


def extract_unique_user_sets(bus_user_dict):
    return {bus_id: set(users.keys()) for bus_id, users in bus_user_dict.items()}


def compute_global_average(train_rdd):
    total, count = train_rdd.map(lambda x: (x[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    return total / count


user_avg_dict = compute_avg_dict(user_bus_dict)
bus_avg_dict = compute_avg_dict(bus_user_dict)
bus_user_unique = extract_unique_user_sets(bus_user_dict)
global_ans_avg = compute_global_average(data_train)
