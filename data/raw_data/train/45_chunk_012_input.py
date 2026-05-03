def weighted_pearson(r_a, r_b, common, mu_a, mu_b):
    if len(common) < 2:
        return 0.0
    dx = [r_a[u] - mu_a for u in common]
    dy = [r_b[u] - mu_b for u in common]
    num = sum(x * y for x, y in zip(dx, dy))
    denom = (sum(x ** 2 for x in dx) ** 0.5) * (sum(y ** 2 for y in dy) ** 0.5)
    return 0.0 if denom == 0 else num / denom


def dispatch_cold_start(user_id, business_id, user_bus, bus_user,
                         user_avg, bus_avg, global_avg):
    in_users = user_id in user_bus
    in_bus = business_id in bus_user
    u_mean = user_avg.get(user_id, global_avg)
    b_mean = bus_avg.get(business_id, global_avg)
    baseline = u_mean + b_mean - global_avg
    if not in_users and not in_bus:
        return baseline, 0, True
    if not in_users:
        return b_mean, 0, True
    if not in_bus:
        return u_mean, 0, True
    return baseline, 0, False
