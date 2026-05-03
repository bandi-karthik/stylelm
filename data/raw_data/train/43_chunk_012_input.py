def average_ratings(rating_dict):
    return {entity: sum(r.values()) / len(r) for entity, r in rating_dict.items()}


def unique_raters(bus_user_dict):
    return {bus_id: set(users.keys()) for bus_id, users in bus_user_dict.items()}


user_avg_dict = average_ratings(user_bus_dict)
bus_avg_dict = average_ratings(bus_user_dict)
bus_user_unique = unique_raters(bus_user_dict)
