def usrfeatures(l):
    # will take the user features usingthe function from json
    obj = json.loads(l)
    user_id = obj.get('user_id','')
    review_cnt = obj.get('review_count',0)
    avg_stars = obj.get('average_stars',None)
    use = obj.get('useful',0)
    cool = obj.get('cool',0)
    funny = obj.get('funny',0)
    fans = obj.get('fans',0)

    cur_sum = 0
    for i in obj:
        if i.startswith('compliment_'):
            cur_sum = cur_sum + int(obj[i])
    friends = obj.get('friends',"None")
    if friends=='None' or friends is None:
        frnd_cnt = 0
    else:
        frnd_cnt = len(friends.split(','))

    yelp_start = obj.get('yelping_since','2018-01-01')
    year = int(yelp_start.split('-')[0])
    yelp_years = 2022 - year 

    elite = obj.get('elite','None')
    if elite == 'None' or elite is None:
        elite_cnt = 0 
    else:
        elite_cnt = len(str(elite).split(','))
    
    return (user_id, {
        "user_review_cnt": review_cnt,
        "user_avg_stars": avg_stars,
        "user_use": use,
        "user_funny": funny,
        "user_cool": cool,
        "user_fans": fans,
        "user_cur_sum": cur_sum,
        "user_friend_cnt": frnd_cnt,
        "user_yelp_years": yelp_years,
        "user_elite_count": elite_cnt
    })
