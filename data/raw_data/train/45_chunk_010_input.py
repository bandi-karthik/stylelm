def load_all_features(spark_context, folder):
    bus_features = (spark_context
                    .textFile(os.path.join(folder, 'business.json'))
                    .map(parse_business_features)
                    .collectAsMap())
    user_features = (spark_context
                     .textFile(os.path.join(folder, 'user.json'))
                     .map(parse_user_features)
                     .collectAsMap())
    checkin_counts = (spark_context
                      .textFile(os.path.join(folder, 'checkin.json'))
                      .map(lambda line: (json.loads(line).get('business_id', ''),
                                         sum(json.loads(line).get('time', {}).values())))
                      .collectAsMap())
    return bus_features, user_features, checkin_counts


bus_feat, usr_feat, checkin_d = load_all_features(spark_context, folder)
