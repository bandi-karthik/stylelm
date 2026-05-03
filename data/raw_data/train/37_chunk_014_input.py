def assemble_and_save(output_path, total, yr2018, n_users, top_users, n_biz, top_biz, ctx):
    result = {
        "n_review": total, "n_review_2018": yr2018,
        "n_user": n_users, "top10_user": top_users,
        "n_business": n_biz, "top10_business": top_biz
    }
    with open(output_path, 'w') as f:
        json.dump(result, f)
    ctx.stop()


assemble_and_save(output_filepath, total_reviews, reviews_2018, n_user,
                  top10_users, n_business, top10_businesses, spark_context)
