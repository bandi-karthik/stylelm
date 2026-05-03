def jaccard(a,b):
    intersect = (a&b)
    uni = (a|b)
    len_1 = len(intersect)
    len_2 = len(uni)
    if len_2 == 0:
        return 0.0
    return len_1/len_2
