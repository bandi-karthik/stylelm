def pearson_similarity(ratings_a, ratings_b, common_users, mean_a, mean_b):
    if len(common_users) < 2:
        return 0.0

    numerator = sum((ratings_a[u] - mean_a) * (ratings_b[u] - mean_b) for u in common_users)
    var_a = sum((ratings_a[u] - mean_a) ** 2 for u in common_users)
    var_b = sum((ratings_b[u] - mean_b) ** 2 for u in common_users)

    denominator = (var_a ** 0.5) * (var_b ** 0.5)
    if denominator == 0:
        return 0.0

    return numerator / denominator
