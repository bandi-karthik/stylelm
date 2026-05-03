    total_reviews = reviews.count()

    reviews_2018 = reviews.filter(lambda x: '2018' in x['date'])
    reviews_2018 = reviews_2018.count()
