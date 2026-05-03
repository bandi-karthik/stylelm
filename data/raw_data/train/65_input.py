import sys
import time
from pyspark import SparkContext


def calculate_pearson_similarity(first_ratings, second_ratings, common_users, first_average, second_average):
    if len(common_users) < 2:
        return 0.0

    numerator = 0.0
    first_denominator = 0.0
    second_denominator = 0.0

    for user_id in common_users:
        first_diff = first_ratings[user_id] - first_average
        second_diff = second_ratings[user_id] - second_average
        numerator += first_diff * second_diff
        first_denominator += first_diff * first_diff
        second_denominator += second_diff * second_diff

    if first_denominator == 0 or second_denominator == 0:
        return 0.0
    return numerator / ((first_denominator ** 0.5) * (second_denominator ** 0.5))


def predict_rating(user_id, business_id, user_business_ratings, business_user_ratings,
                   business_user_sets, user_averages, business_averages, global_average):
    user_exists = user_id in user_business_ratings
    business_exists = business_id in business_user_ratings

    user_average = user_averages.get(user_id, global_average)
    business_average = business_averages.get(business_id, global_average)
    baseline_prediction = user_average + business_average - global_average

    if not user_exists and not business_exists:
        return baseline_prediction
    if not user_exists:
        return business_average
    if not business_exists:
        return user_average

    target_users = business_user_sets[business_id]
    target_average = business_averages.get(business_id, global_average)
    neighbors = []

    for neighbor_business, neighbor_rating in user_business_ratings[user_id].items():
        if neighbor_business == business_id or neighbor_business not in business_user_sets:
            continue

        common_users = target_users & business_user_sets[neighbor_business]
        if len(common_users) < 2:
            neighbor_average = business_averages.get(neighbor_business, global_average)
            if neighbor_average != 0:
                similarity = target_average / neighbor_average
                if 0 < similarity < 1:
                    neighbors.append((similarity, neighbor_rating))
            continue

        similarity = calculate_pearson_similarity(
            business_user_ratings[business_id],
            business_user_ratings[neighbor_business],
            common_users,
            target_average,
            business_averages.get(neighbor_business, global_average)
        )

        if 0 < similarity < 1:
            neighbors.append((similarity, neighbor_rating))
        elif similarity >= 1:
            neighbors.append((1.0 / similarity, neighbor_rating))

    if not neighbors:
        return baseline_prediction

    neighbors.sort(key=lambda item: -item[0])
    top_neighbors = neighbors[:30]

    weighted_sum = sum(similarity * rating for similarity, rating in top_neighbors)
    weight_total = sum(abs(similarity) for similarity, _ in top_neighbors)
    if weight_total == 0:
        return baseline_prediction

    prediction = weighted_sum / weight_total
    return max(1.0, min(5.0, prediction))


def average_from_nested_ratings(rating_map):
    averages = {}
    for key, values in rating_map.items():
        ratings = list(values.values())
        averages[key] = sum(ratings) / len(ratings)
    return averages


if __name__ == "__main__":
    start_time = time.time()

    train_file = sys.argv[1]
    test_file = sys.argv[2]
    output_file = sys.argv[3]

    spark_context = SparkContext(appName="task2_1")
    spark_context.setLogLevel("ERROR")

    train_rdd = spark_context.textFile(train_file)
    train_header = train_rdd.first()
    train_data = (train_rdd
                  .filter(lambda line: line != train_header)
                  .map(lambda line: line.split(","))
                  .map(lambda row: (row[0], row[1], float(row[2]))))
    train_data.persist()

    user_business_ratings = (train_data
                             .map(lambda row: (row[0], (row[1], row[2])))
                             .groupByKey()
                             .mapValues(lambda values: {business: rating for business, rating in values})
                             .collectAsMap())
    business_user_ratings = (train_data
                             .map(lambda row: (row[1], (row[0], row[2])))
                             .groupByKey()
                             .mapValues(lambda values: {user: rating for user, rating in values})
                             .collectAsMap())

    user_averages = average_from_nested_ratings(user_business_ratings)
    business_averages = average_from_nested_ratings(business_user_ratings)
    business_user_sets = {business: set(ratings.keys()) for business, ratings in business_user_ratings.items()}

    total_rating, total_count = train_data.map(lambda row: (row[2], 1)).reduce(lambda first, second: (first[0] + second[0], first[1] + second[1]))
    global_average = total_rating / total_count

    test_rdd = spark_context.textFile(test_file)
    test_header = test_rdd.first()
    test_pairs = (test_rdd
                  .filter(lambda line: line != test_header)
                  .map(lambda line: line.split(","))
                  .map(lambda row: (row[0], row[1]))
                  .collect())

    predictions = []
    for user_id, business_id in test_pairs:
        prediction = predict_rating(user_id, business_id, user_business_ratings, business_user_ratings,
                                    business_user_sets, user_averages, business_averages, global_average)
        predictions.append((user_id, business_id, prediction))

    with open(output_file, "w") as output:
        output.write("user_id, business_id, prediction\n")
        for user_id, business_id, prediction in predictions:
            output.write(f"{user_id},{business_id},{prediction}\n")

    print(f"Duration: {time.time() - start_time}")
    spark_context.stop()
