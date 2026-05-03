def load_supplementary_features(spark_context, data_folder):
    bus_features = (spark_context
                    .textFile(os.path.join(data_folder, 'business.json'))
                    .map(extract_business_features)
                    .collectAsMap())

    usr_features = (spark_context
                    .textFile(os.path.join(data_folder, 'user.json'))
                    .map(extract_user_features)
                    .collectAsMap())

    checkin_counts = (spark_context
                      .textFile(os.path.join(data_folder, 'checkin.json'))
                      .map(parse_checkin)
                      .collectAsMap())

    tip_rdd = spark_context.textFile(os.path.join(data_folder, 'tip.json'))
    tip_bus_counts = tip_rdd.map(parse_tip_business).map(lambda x: (x, 1)).reduceByKey(lambda a, b: a + b).collectAsMap()
    tip_usr_counts = tip_rdd.map(parse_tip_user).map(lambda x: (x, 1)).reduceByKey(lambda a, b: a + b).collectAsMap()

    photo_counts = (spark_context
                    .textFile(os.path.join(data_folder, 'photo.json'))
                    .map(parse_photo_business)
                    .map(lambda x: (x, 1))
                    .reduceByKey(lambda a, b: a + b)
                    .collectAsMap())

    return bus_features, usr_features, checkin_counts, tip_bus_counts, tip_usr_counts, photo_counts


bus_features, usr_features, checkin_d, tip_bus_d, tip_usr_d, photo_d = load_supplementary_features(spark_context, folder)
