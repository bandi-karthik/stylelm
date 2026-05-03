import sys
import time
import math
from itertools import combinations
from pyspark import SparkContext


def normalize_date(date_text):
    date_text = date_text.strip()
    if "-" in date_text and len(date_text) >= 8 and date_text[:4].isdigit():
        year, month, day = date_text.split("-")[:3]
        return f"{int(month)}/{int(day)}/{year[2:]}"
    if "/" in date_text:
        month, day, year = date_text.split("/")[:3]
        short_year = year[2:] if len(year) == 4 else year
        return f"{int(month)}/{int(day)}/{short_year}"
    return date_text


def clean_raw_record(line):
    columns = [value.strip().strip('"') for value in line.split(",")]
    customer_key = normalize_date(columns[0]) + "-" + columns[1]
    try:
        product_id = str(int(float(columns[5])))
    except ValueError:
        product_id = columns[5]
    return customer_key, product_id


def clean_preprocessed_record(line):
    columns = [value.strip().strip('"') for value in line.split(",")]
    try:
        product_id = str(int(float(columns[1])))
    except ValueError:
        product_id = columns[1]
    return columns[0], product_id


def count_single_items(baskets):
    counts = {}
    for basket in baskets:
        for item in basket:
            counts[item] = counts.get(item, 0) + 1
    return counts


def build_candidates(previous_frequent, size):
    if size == 2:
        items = sorted(itemset[0] for itemset in previous_frequent)
        return [tuple(pair) for pair in combinations(items, 2)]

    previous_set = set(previous_frequent)
    candidates = set()
    for left_index in range(len(previous_frequent)):
        for right_index in range(left_index + 1, len(previous_frequent)):
            left = previous_frequent[left_index]
            right = previous_frequent[right_index]
            if left[:size - 2] != right[:size - 2]:
                continue
            candidate = tuple(sorted(set(left) | set(right)))
            if len(candidate) != size:
                continue
            if all(candidate[:i] + candidate[i + 1:] in previous_set for i in range(size)):
                candidates.add(candidate)
    return sorted(candidates)


def count_candidates_in_baskets(baskets, candidates):
    frozen_candidates = {candidate: frozenset(candidate) for candidate in candidates}
    counts = {}
    for basket in baskets:
        for candidate, candidate_set in frozen_candidates.items():
            if candidate_set.issubset(basket):
                counts[candidate] = counts.get(candidate, 0) + 1
    return counts


def apriori_partition(iterator, total_baskets, support):
    baskets = [frozenset(basket) for basket in iterator]
    if not baskets:
        return []

    local_support = math.ceil(support * len(baskets) / total_baskets)
    results = []

    item_counts = count_single_items(baskets)
    frequent = sorted((item,) for item, count in item_counts.items() if count >= local_support)
    results.extend(frequent)

    size = 2
    while frequent:
        candidates = build_candidates(frequent, size)
        if not candidates:
            break
        counts = count_candidates_in_baskets(baskets, candidates)
        frequent = sorted(candidate for candidate, count in counts.items() if count >= local_support)
        results.extend(frequent)
        size += 1

    return results


def count_candidates_globally(iterator, candidates, candidate_sets):
    counts = {}
    for basket in iterator:
        basket_set = frozenset(basket)
        for candidate in candidates:
            if candidate_sets[candidate].issubset(basket_set):
                counts[candidate] = counts.get(candidate, 0) + 1
    return counts.items()


def format_itemsets(itemsets):
    grouped = {}
    for itemset in sorted(itemsets, key=lambda value: (len(value), value)):
        grouped.setdefault(len(itemset), [])
        grouped[len(itemset)].append(f"('{itemset[0]}')" if len(itemset) == 1 else str(itemset))
    return "\n\n".join(",".join(grouped[size]) for size in sorted(grouped))


if __name__ == "__main__":
    start_time = time.time()

    filter_threshold = int(sys.argv[1])
    support = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4]

    spark_context = SparkContext(appName="task2")
    spark_context.setLogLevel("ERROR")

    raw_data = spark_context.textFile(input_file)
    header = raw_data.first()
    header_columns = header.strip().split(",")

    if len(header_columns) > 2:
        cleaned_data = raw_data.filter(lambda line: line != header).map(clean_raw_record)
    else:
        cleaned_data = raw_data.filter(lambda line: line != header).map(clean_preprocessed_record)

    baskets = (cleaned_data
               .groupByKey()
               .map(lambda row: list(set(row[1])))
               .filter(lambda basket: len(basket) > filter_threshold))
    baskets.persist()
    total_baskets = baskets.count()

    candidates = baskets.mapPartitions(lambda part: apriori_partition(part, total_baskets, support)).distinct().collect()
    candidates = sorted(set(candidates), key=lambda value: (len(value), value))
    candidate_sets = {candidate: frozenset(candidate) for candidate in candidates}

    broadcast_candidates = spark_context.broadcast(candidates)
    broadcast_sets = spark_context.broadcast(candidate_sets)

    frequent_itemsets = (baskets
                         .mapPartitions(lambda part: count_candidates_globally(part, broadcast_candidates.value, broadcast_sets.value))
                         .reduceByKey(lambda first, second: first + second)
                         .filter(lambda item: item[1] >= support)
                         .map(lambda item: item[0])
                         .collect())

    with open(output_file, "w") as output:
        output.write("Candidates:\n")
        output.write(format_itemsets(candidates) + "\n\n")
        output.write("Frequent Itemsets:\n")
        output.write(format_itemsets(frequent_itemsets))

    print(f"Duration: {time.time() - start_time}")
    spark_context.stop()
