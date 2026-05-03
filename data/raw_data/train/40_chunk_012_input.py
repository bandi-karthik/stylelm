def write_apriori_results(output_path, candidates, frequent):
    with open(output_path, 'w') as f:
        f.write("Candidates:\n")
        f.write(format_itemsets(candidates) + "\n\n")
        f.write("Frequent Itemsets:\n")
        f.write(format_itemsets(frequent))


write_apriori_results(output_file, distinct_values, frequent_itemsets)
end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
