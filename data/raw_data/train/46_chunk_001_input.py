def generate_user_pairs(user_list):
    users = sorted(user_list)
    return [((users[i], users[j]), 1)
            for i in range(len(users))
            for j in range(i + 1, len(users))]
