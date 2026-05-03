import sys
import json
import time
from pyspark import SparkContext


def count_top_entities(keyed_rdd, n=10):
    return (keyed_rdd
            .reduceByKey(lambda a, b: a + b)
            .takeOrdered(n, key=lambda x: (-x[1], x[0])))


def profile_partition(keyed_rdd, top_n=10):
    parts = keyed_rdd.getNumPartitions()
    sizes = keyed_rdd.glom().map(len).collect()
    t0 = time.time()
    top = count_top_entities(keyed_rdd, top_n)
    elapsed = time.time() - t0
    return parts, sizes, top, elapsed


if __name__ == "__main__":
    review_filepath, output_filepath = sys.argv[1], sys.argv[2]
    n_partition = int(sys.argv[3])
    ctx = SparkContext(appName="task2")
    reviews = ctx.textFile(review_filepath).map(json.loads)
    default_rdd = reviews.map(lambda r: (r['business_id'], 1))
    old_part_count, old_buckets_len, old_business_ordered, old_total_time = profile_partition(default_rdd)
