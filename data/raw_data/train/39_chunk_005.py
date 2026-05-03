    total_c = load_return(all_cities=True)
    average_c = total_c.mapValues(lambda x: x[0] / x[1])
    all_cities = average_c.collect()
    all_cities_sorted = sorted(all_cities, key=lambda x: (-x[1], x[0]))

    with open(output_filepath_a, 'w') as f:
        f.write("city,stars\n")
        for city, stars in all_cities_sorted:
            f.write(f'{city},{stars}\n')

    # Method 1
    city_totals_m1, start_time_m1 = load_return()
    city_avg_m1 = city_totals_m1.mapValues(lambda x: x[0] / x[1]).collect()
    sorted_m1 = sorted(city_avg_m1, key=lambda x: (-x[1], x[0]))
    print(sorted_m1[:10])
    end_time_m1 = time.time() - start_time_m1

    # Method 2
    city_stars_m2, start_time_m2 = load_return()
    city_avg_m2 = city_stars_m2.mapValues(lambda x: x[0] / x[1])
    sorted_m2 = city_avg_m2.sortBy(lambda x: (-x[1], x[0])).take(10)
    print(sorted_m2)
    end_time_m2 = time.time() - start_time_m2
