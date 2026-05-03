import sys
import json
import time
from pyspark import SparkContext as sc

def order_result(rows, inp):
    return inp.takeOrdered(rows, key=lambda x: (-x[1], x[0]))

if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]
    n_partition = int(sys.argv[3])

    spark_c_initial = sc(appName="task2")
    text_rdd = spark_c_initial.textFile(review_filepath)
    reviews = text_rdd.map(json.loads)
