def filter_by_jaccard(candidate_pairs, entity_sets, threshold=0.5):
    results = []
    for a, b in candidate_pairs:
        sim = jaccard_similarity(entity_sets[a], entity_sets[b])
        if sim >= threshold:
            results.append((a, b, sim))
    return sorted(results, key=lambda x: (x[0], x[1]))


similar_pairs = filter_by_jaccard(candidates, business_user_sets, threshold=0.5)

with open(out_file, 'w') as f:
    f.write("business_id_1, business_id_2, similarity\n")
    for b1, b2, sim in similar_pairs:
        f.write(f"{b1},{b2},{sim}\n")

end_time = time.time()
print(f"Duration: {end_time - start_time}")
spark_context.stop()
