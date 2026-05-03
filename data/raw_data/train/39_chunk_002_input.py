def compute_city_averages(city_totals_rdd):
    return city_totals_rdd.mapValues(lambda totals: totals[0] / totals[1])


def write_city_averages_csv(city_averages, output_path):
    sorted_cities = sorted(city_averages, key=lambda x: (-x[1], x[0]))
    with open(output_path, 'w') as f:
        f.write("city,stars\n")
        for city, avg_stars in sorted_cities:
            f.write(f"{city},{avg_stars}\n")


city_totals = compute_city_star_totals(spark_context, review_filepath, business_filepath)
city_averages = compute_city_averages(city_totals).collect()
write_city_averages_csv(city_averages, output_filepath_a)
