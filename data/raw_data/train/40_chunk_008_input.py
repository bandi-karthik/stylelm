def write_son_output(output_path, candidates, frequent_itemsets):
    with open(output_path, 'w') as f:
        f.write("Candidates:\n")
        f.write(format_itemsets(candidates) + "\n\n")
        f.write("Frequent Itemsets:\n")
        f.write(format_itemsets(frequent_itemsets))


write_son_output(output_file, candidates, frequent_itemsets)

end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
