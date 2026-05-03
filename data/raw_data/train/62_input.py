import sys
import time
import math
from itertools import combinations
from pyspark import SparkContext


def get_partition_support(partition_size, total_baskets, support):
    return math.ceil(support * (partition_size / total_baskets))


def count_singletons(baskets):
    counts = {}
    for basket in baskets:
        for item in basket:
            counts[item] = counts.get(item, 0) + 1
    return counts


def generate_candidates(previous_frequent, size):
    if size == 2:
        items = sorted(itemset[0] for itemset in previous_frequent)
        return [tuple(pair) for pair in combinations(items, 2)]

    previous_set = set(previous_frequent)
    candidates = set()
    ordered_previous = sorted(previous_frequent)

    for first_index in range(len(ordered_previous)):
        for second_index in range(first_index + 1, len(ordered_previous)):
            first = ordered_previous[first_index]
            second = ordered_previous[second_index]
            if first[:size - 2] != second[:size - 2]:
                continue

            merged = tuple(sorted(set(first) | set(second)))
            if len(merged) != size:
                continue

            all_subsets_frequent = True
            for removed_index in range(size):
                subset = merged[:removed_index] + merged[removed_index + 1:]
                if subset not in previous_set:
                    all_subsets_frequent = False
                    break

            if all_subsets_frequent:
                candidates.add(merged)

    return sorted(candidates)


def count_candidates(baskets, candidates):
    candidate_sets = {candidate: frozenset(candidate) for candidate in candidates}
    counts = {}
    for basket in baskets:
        for candidate, candidate_set in candidate_sets.items():
            if candidate_set.issubset(basket):
                counts[candidate] = counts.get(candidate, 0) + 1
    return counts


def apriori_partition(iterator, total_baskets, support):
    baskets = [frozenset(basket) for basket in iterator]
    if not baskets:
        return []

    local_support = get_partition_support(len(baskets), total_baskets, support)
    frequent_itemsets = []

    singleton_counts = count_singletons(baskets)
    previous_frequent = sorted((item,) for item, count in singleton_counts.items() if count >= local_support)
    frequent_itemsets.extend(previous_frequent)

    size = 2
    while previous_frequent:
        candidates = generate_candidates(previous_frequent, size)
        if not candidates:
            break

        candidate_counts = count_candidates(baskets, candidates)
        previous_frequent = sorted(candidate for candidate, count in candidate_counts.items() if count >= local_support)
        frequent_itemsets.extend(previous_frequent)
        size += 1

    return frequent_itemsets


def format_itemsets(itemsets):
    grouped = {}
    for itemset in sorted(itemsets, key=lambda value: (len(value), value)):
        grouped.setdefault(len(itemset), [])
        if len(itemset) == 1:
            grouped[len(itemset)].append(f"('{itemset[0]}')")
        else:
            grouped[len(itemset)].append(str(itemset))

    return "\n\n".join(",".join(grouped[size]) for size in sorted(grouped))


def count_global_candidates(iterator, candidates, candidate_sets):
    counts = {}
    for basket in iterator:
        basket_set = frozenset(basket)
        for candidate in candidates:
            if candidate_sets[candidate].issubset(basket_set):
                counts[candidate] = counts.get(candidate, 0) + 1
    return counts.items()


if __name__ == "__main__":
    start_time = time.time()

    case_number = int(sys.argv[1])
    support = int(sys.argv[2])
    input_file = sys.argv[3]
    output_file = sys.argv[4]

    spark_context = SparkContext(appName="task1")
    spark_context.setLogLevel("ERROR")

    raw_data = spark_context.textFile(input_file)
    header = raw_data.first()
    rows = raw_data.filter(lambda line: line != header).map(lambda line: line.split(","))

    if case_number == 1:
        baskets = rows.map(lambda row: (row[0].strip(), row[1].strip())).groupByKey().map(lambda row: list(set(row[1])))
    else:
        baskets = rows.map(lambda row: (row[1].strip(), row[0].strip())).groupByKey().map(lambda row: list(set(row[1])))

    baskets.persist()
    total_baskets = baskets.count()

    candidates = baskets.mapPartitions(lambda part: apriori_partition(part, total_baskets, support)).distinct().collect()
    candidates = sorted(set(candidates), key=lambda value: (len(value), value))
    candidate_sets = {candidate: frozenset(candidate) for candidate in candidates}

    broadcast_candidates = spark_context.broadcast(candidates)
    broadcast_candidate_sets = spark_context.broadcast(candidate_sets)

    frequent_itemsets = (baskets
                         .mapPartitions(lambda part: count_global_candidates(part, broadcast_candidates.value, broadcast_candidate_sets.value))
                         .reduceByKey(lambda first, second: first + second)
                         .filter(lambda row: row[1] >= support)
                         .map(lambda row: row[0])
                         .collect())

    with open(output_file, "w") as output:
        output.write("Candidates:\n")
        output.write(format_itemsets(candidates) + "\n\n")
        output.write("Frequent Itemsets:\n")
        output.write(format_itemsets(frequent_itemsets))

    print(f"Duration: {time.time() - start_time}")
    spark_context.stop()
