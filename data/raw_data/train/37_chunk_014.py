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
