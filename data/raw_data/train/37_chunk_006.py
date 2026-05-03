    business_top10 = reviews.map(lambda x: (x['business_id'], 1)).reduceByKey(lambda a, b: a + b)
    business_top10_ordered = business_top10.takeOrdered(10, key=lambda x: (-x[1], x[0]))

    result = {
        "n_review": total_reviews,
        "n_review_2018": reviews_2018,
        "n_user": n_user,
        "top10_user": user_top10_orderd,
        "n_business": n_business,
        "top10_business": business_top10_ordered
    }

    with open(output_filepath, 'w') as f:
        json.dump(result, f)

    spark_c_initial.stop()
