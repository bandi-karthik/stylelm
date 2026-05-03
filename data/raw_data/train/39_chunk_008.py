if __name__ == "__main__":
    review_filepath = sys.argv[1]
    business_filepath = sys.argv[2]
    output_filepath_a = sys.argv[3]
    output_filepath_b = sys.argv[4]

    spark_c_initial = sc(appName="task3")

    total_c = load_return(all_cities=True)
    average_c = total_c.mapValues(lambda x: x[0] / x[1])
    all_cities = average_c.collect()
    all_cities_sorted = sorted(all_cities, key=lambda x: (-x[1], x[0]))

    with open(output_filepath_a, 'w') as f:
        f.write("city,stars\n")
        for city, stars in all_cities_sorted:
            f.write(f'{city},{stars}\n')
