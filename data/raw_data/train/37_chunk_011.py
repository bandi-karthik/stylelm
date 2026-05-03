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
    reviews_2018 = reviews.filter(lambda x: '2018' in x['date']).count()
