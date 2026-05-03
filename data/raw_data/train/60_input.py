import sys
import json
import time
from pyspark import SparkContext


def get_top_businesses(business_counts, limit=10):
    return business_counts.takeOrdered(limit, key=lambda item: (-item[1], item[0]))


def summarize_partitions(pair_rdd):
    return pair_rdd.getNumPartitions(), pair_rdd.glom().map(len).collect()


def run_business_count(pair_rdd):
    start_time = time.time()
    business_counts = pair_rdd.reduceByKey(lambda first, second: first + second)
    top_businesses = get_top_businesses(business_counts)
    elapsed_time = time.time() - start_time
    return top_businesses, elapsed_time


if __name__ == "__main__":
    review_filepath = sys.argv[1]
    output_filepath = sys.argv[2]
    num_partitions = int(sys.argv[3])

    spark_context = SparkContext(appName="task2")
    reviews = spark_context.textFile(review_filepath).map(json.loads)

    default_pairs = reviews.map(lambda review: (review["business_id"], 1))
    default_partition_count, default_partition_sizes = summarize_partitions(default_pairs)
    _, default_runtime = run_business_count(default_pairs)

    custom_pairs = (reviews
                    .map(lambda review: (review["business_id"], 1))
                    .partitionBy(num_partitions, lambda key: hash(key) % num_partitions))
    custom_partition_count, custom_partition_sizes = summarize_partitions(custom_pairs)
    _, custom_runtime = run_business_count(custom_pairs)

    result = {
        "default": {
            "n_partition": default_partition_count,
            "n_items": default_partition_sizes,
            "exe_time": default_runtime
        },
        "customized": {
            "n_partition": custom_partition_count,
            "n_items": custom_partition_sizes,
            "exe_time": custom_runtime
        }
    }

    with open(output_filepath, "w") as output_file:
        json.dump(result, output_file)

    spark_context.stop()
