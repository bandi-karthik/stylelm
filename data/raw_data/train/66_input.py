import sys
import time
import json
import os
from pyspark import SparkContext
from xgboost import XGBRegressor


def parse_business_features(line):
    business = json.loads(line)
    attributes = business.get("attributes") or {}
    price_range = attributes.get("RestaurantsPriceRange2") if isinstance(attributes, dict) else None
    try:
        price_range = int(price_range) if price_range is not None else None
    except ValueError:
        price_range = None

    categories = business.get("categories")
    category_count = len(categories.split(",")) if isinstance(categories, str) and categories else 0

    return business.get("business_id", ""), {
        "stars": business.get("stars"),
        "review_count": business.get("review_count", 0),
        "is_open": business.get("is_open", 0),
        "latitude": business.get("latitude"),
        "longitude": business.get("longitude"),
        "price_range": price_range,
        "category_count": category_count
    }


def parse_user_features(line):
    user = json.loads(line)
    compliment_total = sum(int(value) for key, value in user.items() if key.startswith("compliment_"))

    friends = user.get("friends", "None")
    friend_count = 0 if friends in (None, "None") else len(friends.split(","))

    try:
        yelp_years = 2022 - int(user.get("yelping_since", "2018-01-01").split("-")[0])
    except ValueError:
        yelp_years = 4

    elite = user.get("elite", "None")
    elite_count = 0 if elite in (None, "None") else len(str(elite).split(","))

    return user.get("user_id", ""), {
        "review_count": user.get("review_count", 0),
        "average_stars": user.get("average_stars"),
        "useful": user.get("useful", 0),
        "funny": user.get("funny", 0),
        "cool": user.get("cool", 0),
        "fans": user.get("fans", 0),
        "compliments": compliment_total,
        "friends": friend_count,
        "yelp_years": yelp_years,
        "elite_count": elite_count
    }


def parse_checkin_count(line):
    checkin = json.loads(line)
    return checkin.get("business_id", ""), sum((checkin.get("time") or {}).values())


def parse_business_id(line):
    return json.loads(line).get("business_id", "")


def parse_user_id(line):
    return json.loads(line).get("user_id", "")


def build_feature_vector(user_id, business_id, user_features, business_features, checkins,
                         business_tips, user_tips, business_photos,
                         train_user_averages, train_business_averages, global_average):
    user = user_features.get(user_id, {})
    business = business_features.get(business_id, {})

    user_average = user.get("average_stars", global_average) or global_average
    business_stars = business.get("stars", global_average) or global_average

    latitude = business.get("latitude", 0) or 0
    longitude = business.get("longitude", 0) or 0
    price_range = business.get("price_range", 2) or 2

    return [
        user_average,
        user.get("review_count", 0),
        user.get("useful", 0),
        user.get("funny", 0),
        user.get("cool", 0),
        user.get("fans", 0),
        user.get("compliments", 0),
        user.get("friends", 0),
        user.get("yelp_years", 0),
        user.get("elite_count", 0),
        business_stars,
        business.get("review_count", 0),
        business.get("is_open", 1),
        latitude,
        longitude,
        price_range,
        business.get("category_count", 0),
        checkins.get(business_id, 0),
        business_tips.get(business_id, 0),
        user_tips.get(user_id, 0),
        business_photos.get(business_id, 0),
        train_user_averages.get(user_id, global_average),
        train_business_averages.get(business_id, global_average),
        user_average - business_stars
    ]


if __name__ == "__main__":
    start_time = time.time()

    folder = sys.argv[1]
    test_file = sys.argv[2]
    output_file = sys.argv[3]

    spark_context = SparkContext(appName="task2_2")
    spark_context.setLogLevel("ERROR")

    train_rdd = spark_context.textFile(os.path.join(folder, "yelp_train.csv"))
    train_header = train_rdd.first()
    train_data = train_rdd.filter(lambda line: line != train_header).map(lambda line: line.split(",")).map(lambda row: (row[0], row[1], float(row[2])))
    train_data.persist()

    train_user_averages = train_data.map(lambda row: (row[0], (row[2], 1))).reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1])).mapValues(lambda value: value[0] / value[1]).collectAsMap()
    train_business_averages = train_data.map(lambda row: (row[1], (row[2], 1))).reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1])).mapValues(lambda value: value[0] / value[1]).collectAsMap()
    rating_sum, rating_count = train_data.map(lambda row: (row[2], 1)).reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]))
    global_average = rating_sum / rating_count

    business_features = spark_context.textFile(os.path.join(folder, "business.json")).map(parse_business_features).collectAsMap()
    user_features = spark_context.textFile(os.path.join(folder, "user.json")).map(parse_user_features).collectAsMap()
    checkins = spark_context.textFile(os.path.join(folder, "checkin.json")).map(parse_checkin_count).collectAsMap()

    tips = spark_context.textFile(os.path.join(folder, "tip.json"))
    business_tips = tips.map(parse_business_id).map(lambda value: (value, 1)).reduceByKey(lambda a, b: a + b).collectAsMap()
    user_tips = tips.map(parse_user_id).map(lambda value: (value, 1)).reduceByKey(lambda a, b: a + b).collectAsMap()
    business_photos = spark_context.textFile(os.path.join(folder, "photo.json")).map(parse_business_id).map(lambda value: (value, 1)).reduceByKey(lambda a, b: a + b).collectAsMap()

    x_train = []
    y_train = []
    for user_id, business_id, stars in train_data.collect():
        x_train.append(build_feature_vector(user_id, business_id, user_features, business_features, checkins,
                                            business_tips, user_tips, business_photos,
                                            train_user_averages, train_business_averages, global_average))
        y_train.append(stars)

    model = XGBRegressor(n_estimators=300, max_depth=6, learning_rate=0.08, subsample=0.8,
                         colsample_bytree=0.8, reg_alpha=0.1, reg_lambda=1.0, seed=50)
    model.fit(x_train, y_train)

    test_rdd = spark_context.textFile(test_file)
    test_header = test_rdd.first()
    test_pairs = test_rdd.filter(lambda line: line != test_header).map(lambda line: line.split(",")).map(lambda row: (row[0], row[1])).collect()
    x_test = [build_feature_vector(user_id, business_id, user_features, business_features, checkins,
                                   business_tips, user_tips, business_photos,
                                   train_user_averages, train_business_averages, global_average)
              for user_id, business_id in test_pairs]

    predictions = model.predict(x_test)

    with open(output_file, "w") as output:
        output.write("user_id, business_id, prediction\n")
        for index, (user_id, business_id) in enumerate(test_pairs):
            prediction = max(1.0, min(5.0, float(predictions[index])))
            output.write(f"{user_id},{business_id},{prediction}\n")

    print(f"Duration: {time.time() - start_time}")
    spark_context.stop()
