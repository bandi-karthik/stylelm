def group_by_size(itemsets):
    groups = {}
    for itemset in sorted(itemsets, key=lambda x: (len(x), x)):
        size = len(itemset)
        groups.setdefault(size, [])
        groups[size].append(f"('{itemset[0]}')" if size == 1 else str(itemset))
    return groups


def format_and_write_results(candidates, frequent, output_path):
    def fmt(itemsets):
        return "\n\n".join(",".join(v) for v in group_by_size(itemsets).values())
    with open(output_path, 'w') as f:
        f.write("Candidates:\n")
        f.write(fmt(candidates) + "\n\n")
        f.write("Frequent Itemsets:\n")
        f.write(fmt(frequent))


format_and_write_results(distinct_values, frequent_itemsets, output_file)
