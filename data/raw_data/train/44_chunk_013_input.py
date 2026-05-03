def load_activity_counts(spark_context, folder):
    checkin_counts = (spark_context
                      .textFile(os.path.join(folder, 'checkin.json'))
                      .map(parse_checkin)
                      .collectAsMap())
    tips = spark_context.textFile(os.path.join(folder, 'tip.json'))
    tip_by_bus = tips.map(parse_tip_business).map(lambda x: (x, 1)).reduceByKey(lambda a, b: a + b).collectAsMap()
    tip_by_user = tips.map(parse_tip_user).map(lambda x: (x, 1)).reduceByKey(lambda a, b: a + b).collectAsMap()
    photo_by_bus = (spark_context
                    .textFile(os.path.join(folder, 'photo.json'))
                    .map(parse_photo_business)
                    .map(lambda x: (x, 1))
                    .reduceByKey(lambda a, b: a + b)
                    .collectAsMap())
    return checkin_counts, tip_by_bus, tip_by_user, photo_by_bus


checkin_d, tip_bus_d, tip_usr_d, photo_d = load_activity_counts(spark_context, folder)
