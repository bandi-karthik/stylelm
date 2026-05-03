def count_valid_businesses(reviews_rdd):
    return (reviews_rdd
            .filter(lambda review: review.get('business_id') is not None and review.get('review_id') is not None)
            .map(lambda review: review['business_id'])
            .distinct()
            .count())


n_business = count_valid_businesses(reviews)
