def weighted_rating_prediction(neighbors, baseline, top_k=30):
    if not neighbors:
        return baseline

    top_neighbors = sorted(neighbors, key=lambda x: -x[0])[:top_k]

    weighted_sum = sum(sim * rating for sim, rating in top_neighbors)
    weight_total = sum(abs(sim) for sim, _ in top_neighbors)

    if weight_total == 0:
        return baseline

    prediction = weighted_sum / weight_total
    return max(1.0, min(5.0, prediction))
