import sys
import json
from pyspark import SparkContext as sc

if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]

    spark_c_initial = sc(appName="task1")
    text_rdd = spark_c_initial.textFile(review_filepath)
    reviews = text_rdd.map(json.loads).persist()
    
    total_reviews = reviews.count()

    reviews_2018 = reviews.filter(lambda x: '2018' in x['date'])
    reviews_2018 = reviews_2018.count()

    n_user = reviews.map(lambda x: x['user_id'])
    # making sure all the users gave review
    n_user = n_user.filter(lambda x: x is not None)
    n_user = n_user.distinct().count()

    top10_user = reviews.map(lambda x: (x['user_id'], 1)).reduceByKey(lambda a, b: a + b)
    user_top10_orderd = top10_user.takeOrdered(10, key=lambda x: (-x[1], x[0]))
    
    # making sure that every businees has a review id
    n_business = reviews.filter(lambda x : x['business_id'] is not None and x['review_id'] is not None)
    n_business = n_business.map(lambda x: x['business_id'])
    n_business =n_business.distinct().count()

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