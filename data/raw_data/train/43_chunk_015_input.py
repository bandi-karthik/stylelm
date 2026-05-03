def build_user_and_bus_maps(train_rdd):
    user_bus = (train_rdd
                .map(lambda x: (x[0], (x[1], x[2])))
                .groupByKey()
                .mapValues(lambda pairs: {b: r for b, r in pairs})
                .collectAsMap())
    bus_user = (train_rdd
                .map(lambda x: (x[1], (x[0], x[2])))
                .groupByKey()
                .mapValues(lambda pairs: {u: r for u, r in pairs})
                .collectAsMap())
    bus_unique = {bus: set(users.keys()) for bus, users in bus_user.items()}
    return user_bus, bus_user, bus_unique


user_bus_dict, bus_user_dict, bus_user_unique = build_user_and_bus_maps(data_train)
