if __name__ == "__main__":
    review_filepath = sys.argv[1]
    business_filepath = sys.argv[2]
    output_filepath_a = sys.argv[3]
    output_filepath_b = sys.argv[4]

    spark_context = SparkContext(appName="task3")
    city_totals = compute_city_star_totals(spark_context, review_filepath, business_filepath)
    city_avgs = city_totals.mapValues(lambda x: x[0] / x[1]).collect()
    ranked = sorted(city_avgs, key=lambda x: (-x[1], x[0]))

    with open(output_filepath_a, 'w') as f:
        f.write("city,stars\n")
        for city, avg in ranked:
            f.write(f"{city},{avg}\n")
