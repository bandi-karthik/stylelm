def pearson_similarity(ratings_x, ratings_y, shared_users, mean_x, mean_y):
    if len(shared_users) < 2:
        return 0.0

    diffs_x = [ratings_x[u] - mean_x for u in shared_users]
    diffs_y = [ratings_y[u] - mean_y for u in shared_users]

    numerator = sum(dx * dy for dx, dy in zip(diffs_x, diffs_y))
    denom = (sum(dx ** 2 for dx in diffs_x) ** 0.5) * (sum(dy ** 2 for dy in diffs_y) ** 0.5)

    return 0.0 if denom == 0 else numerator / denom
