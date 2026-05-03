#  all the usser pairs from busines usr list
def gen_pairs(users):

    user = sorted(list(users))
    n = len(user)
    result = []
    for i in range(n):
        for j in range(i+1,n):
            result.append(((user[i], user[j]), 1))
    return result 
