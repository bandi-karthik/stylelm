def get_city_averages(spark_context, review_path, business_path):
    reviews = spark_context.textFile(review_path).map(json.loads)
    businesses = spark_context.textFile(business_path).map(json.loads)
    stars_by_biz = reviews.map(lambda r: (r['business_id'], r['stars']))
    city_by_biz = businesses.map(lambda b: (b['business_id'], b['city']))
    city_totals = (stars_by_biz
                   .join(city_by_biz)
                   .map(lambda x: (x[1][1], (x[1][0], 1)))
                   .reduceByKey(lambda a, b: (a[0] + b[0], a[1] + b[1]))
                   .mapValues(lambda x: x[0] / x[1]))
    return sorted(city_totals.collect(), key=lambda x: (-x[1], x[0]))


def save_city_averages(sorted_averages, output_path):
    with open(output_path, 'w') as f:
        f.write("city,stars\n")
        for city, avg in sorted_averages:
            f.write(f"{city},{avg}\n")


city_averages_sorted = get_city_averages(spark_context, review_filepath, business_filepath)
save_city_averages(city_averages_sorted, output_filepath_a)
