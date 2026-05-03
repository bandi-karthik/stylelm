def count_reviews_in_year(reviews_rdd, year):
    return reviews_rdd.filter(lambda review: str(year) in review.get('date', '')).count()


total_reviews = reviews.count()
reviews_2018 = count_reviews_in_year(reviews, 2018)
