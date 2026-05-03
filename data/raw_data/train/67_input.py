import sys
import time
import json
import os
from pyspark import SparkContext
from xgboost import XGBRegressor


def pearson_similarity(first_ratings, second_ratings, common_users, first_average, second_average):
    if len(common_users) < 2:
        return 0.0

    numerator = 0.0
    first_norm = 0.0
    second_norm = 0.0
    for user_id in common_users:
        first_diff = first_ratings[user_id] - first_average
        second_diff = second_ratings[user_id] - second_average
        numerator += first_diff * second_diff
        first_norm += first_diff * first_diff
        second_norm += second_diff * second_diff

    if first_norm == 0 or second_norm == 0:
        return 0.0
    return numerator / ((first_norm ** 0.5) * (second_norm ** 0.5))


def collaborative_filtering_prediction(user_id, business_id, user_business_ratings, business_user_ratings,
                                       business_user_sets, user_averages, business_averages, global_average):
    user_average = user_averages.get(user_id, global_average)
    business_average = business_averages.get(business_id, global_average)
    baseline = user_average + business_average - global_average

    if user_id not in user_business_ratings and business_id not in business_user_ratings:
        return baseline, 0
    if user_id not in user_business_ratings:
        return business_average, 0
    if business_id not in business_user_ratings:
        return user_average, 0

    target_users = business_user_sets[business_id]
    target_average = business_averages.get(business_id, global_average)
    neighbors = []

    for neighbor_business, rating in user_business_ratings[user_id].items():
        if neighbor_business == business_id or neighbor_business not in business_user_sets:
            continue
        common_users = target_users & business_user_sets[neighbor_business]
        if len(common_users) < 2:
            neighbor_average = business_averages.get(neighbor_business, global_average)
            if neighbor_average != 0:
                similarity = target_average / neighbor_average
                if 0 < similarity < 1:
                    neighbors.append((similarity, rating))
            continue

        similarity = pearson_similarity(business_user_ratings[business_id], business_user_ratings[neighbor_business],
                                        common_users, target_average, business_averages.get(neighbor_business, global_average))
        if 0 < similarity < 1:
            neighbors.append((similarity, rating))
        elif similarity >= 1:
            neighbors.append((1.0 / similarity, rating))

    if not neighbors:
        return baseline, 0

    neighbors.sort(key=lambda item: -item[0])
    top_neighbors = neighbors[:30]
    weight_total = sum(abs(similarity) for similarity, _ in top_neighbors)
    if weight_total == 0:
        return baseline, 0

    prediction = sum(similarity * rating for similarity, rating in top_neighbors) / weight_total
    return max(1.0, min(5.0, prediction)), len(top_neighbors)


def parse_business_features(line):
    business = json.loads(line)
    attributes = business.get("attributes") or {}
    price_range = attributes.get("RestaurantsPriceRange2") if isinstance(attributes, dict) else None
    try:
        price_range = int(price_range) if price_range is not None else 0
    except ValueError:
        price_range = 0
    return business.get("business_id", ""), {
        "stars": business.get("stars"),
        "review_count": business.get("review_count", 0),
        "price_range": price_range
    }


def parse_user_features(line):
    user = json.loads(line)
    return user.get("user_id", ""), {
        "review_count": user.get("review_count", 0),
        "average_stars": user.get("average_stars"),
        "useful": user.get("useful", 0),
        "funny": user.get("funny", 0),
        "cool": user.get("cool", 0),
        "fans": user.get("fans", 0)
    }


def parse_checkins(line):
    checkin = json.loads(line)
    return checkin.get("business_id", ""), sum((checkin.get("time") or {}).values())


def build_model_features(user_id, business_id, user_features, business_features, checkins, global_average):
    user = user_features.get(user_id, {})
    business = business_features.get(business_id, {})

    business_stars = business.get("stars", global_average) or global_average
    user_average = user.get("average_stars", global_average) or global_average
    price_range = business.get("price_range", 0) or 0

    return [
        business_stars,
        business.get("review_count", 0),
        price_range,
        user.get("review_count", 0),
        user.get("useful", 0),
        user.get("fans", 0),
        user_average,
        user.get("funny", 0),
        user.get("cool", 0),
        checkins.get(business_id, 0)
    ]


def average_ratings(rating_map):
    return {key: sum(values.values()) / len(values) for key, values in rating_map.items()}


if __name__ == "__main__":
    start_time = time.time()

    folder = sys.argv[1]
    test_file = sys.argv[2]
    output_file = sys.argv[3]

    spark_context = SparkContext(appName="task2_3")
    spark_context.setLogLevel("ERROR")

    train_rdd = spark_context.textFile(os.path.join(folder, "yelp_train.csv"))
    train_header = train_rdd.first()
    train_data = train_rdd.filter(lambda line: line != train_header).map(lambda line: line.split(",")).map(lambda row: (row[0], row[1], float(row[2])))
    train_data.persist()

    user_business_ratings = train_data.map(lambda row: (row[0], (row[1], row[2]))).groupByKey().mapValues(lambda values: {business: rating for business, rating in values}).collectAsMap()
    business_user_ratings = train_data.map(lambda row: (row[1], (row[0], row[2]))).groupByKey().mapValues(lambda values: {user: rating for user, rating in values}).collectAsMap()
    user_averages = average_ratings(user_business_ratings)
    business_averages = average_ratings(business_user_ratings)
    business_user_sets = {business: set(user_ratings.keys()) for business, user_ratings in business_user_ratings.items()}

    rating_sum, rating_count = train_data.map(lambda row: (row[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    global_average = rating_sum / rating_count

    business_features = spark_context.textFile(os.path.join(folder, "business.json")).map(parse_business_features).collectAsMap()
    user_features = spark_context.textFile(os.path.join(folder, "user.json")).map(parse_user_features).collectAsMap()
    checkins = spark_context.textFile(os.path.join(folder, "checkin.json")).map(parse_checkins).collectAsMap()

    x_train = []
    y_train = []
    for user_id, business_id, stars in train_data.collect():
        x_train.append(build_model_features(user_id, business_id, user_features, business_features, checkins, global_average))
        y_train.append(stars)

    model = XGBRegressor(n_estimators=100, max_depth=7, learning_rate=0.1, seed=50)
    model.fit(x_train, y_train)

    test_rdd = spark_context.textFile(test_file)
    test_header = test_rdd.first()
    test_pairs = test_rdd.filter(lambda line: line != test_header).map(lambda line: line.split(",")).map(lambda row: (row[0], row[1])).collect()

    x_test = [build_model_features(user_id, business_id, user_features, business_features, checkins, global_average)
              for user_id, business_id in test_pairs]
    model_predictions = model.predict(x_test)

    final_predictions = []
    for index, (user_id, business_id) in enumerate(test_pairs):
        cf_prediction, neighbor_count = collaborative_filtering_prediction(
            user_id, business_id, user_business_ratings, business_user_ratings,
            business_user_sets, user_averages, business_averages, global_average
        )
        model_prediction = max(1.0, min(5.0, float(model_predictions[index])))
        if neighbor_count == 0:
            alpha = 0.05
        elif neighbor_count < 5:
            alpha = 0.10
        elif neighbor_count < 15:
            alpha = 0.15
        else:
            alpha = 0.20
        prediction = alpha * cf_prediction + (1 - alpha) * model_prediction
        final_predictions.append((user_id, business_id, max(1.0, min(5.0, prediction))))

    with open(output_file, "w") as output:
        output.write("user_id, business_id, prediction\n")
        for user_id, business_id, prediction in final_predictions:
            output.write(f"{user_id},{business_id},{prediction}\n")

    print(f"Duration: {time.time() - start_time}")
    spark_context.stop()
