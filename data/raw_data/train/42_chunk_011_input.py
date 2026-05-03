def compute_and_write_similarities(candidate_pairs, entity_sets, output_path, threshold=0.5):
    similar = [(a, b, jaccard_similarity(entity_sets[a], entity_sets[b]))
               for a, b in candidate_pairs
               if jaccard_similarity(entity_sets[a], entity_sets[b]) >= threshold]
    similar.sort(key=lambda x: (x[0], x[1]))
    with open(output_path, 'w') as f:
        f.write("business_id_1, business_id_2, similarity\n")
        for a, b, sim in similar:
            f.write(f"{a},{b},{sim}\n")


compute_and_write_similarities(candidates, business_user_sets, out_file)
end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
