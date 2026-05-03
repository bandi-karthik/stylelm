def get_baseline_prediction(user_id, business_id, user_avg, bus_avg, global_avg):
    user_mean = user_avg.get(user_id, global_avg)
    bus_mean = bus_avg.get(business_id, global_avg)
    return user_mean + bus_mean - global_avg


def predict_rating(user_id, business_id, user_bus, bus_user, bus_user_unique, user_avg, bus_avg, global_avg):
    user_exists = user_id in user_bus
    bus_exists = business_id in bus_user

    baseline = get_baseline_prediction(user_id, business_id, user_avg, bus_avg, global_avg)

    if not user_exists and not bus_exists:
        return baseline
    if not user_exists:
        return bus_avg.get(business_id, global_avg)
    if not bus_exists:
        return user_avg.get(user_id, global_avg)
