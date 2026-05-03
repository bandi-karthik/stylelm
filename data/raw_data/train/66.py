import sys
import time
import json
import os
from pyspark import SparkContext
from xgboost import XGBRegressor

def busfeatures(l):
    # takng the businees fetures from this function from json
    obj = json.loads(l)
    bus_id = obj.get('business_id','')
    stars = obj.get('stars',None)
    review_cnt = obj.get('review_count',0)
    is_open = obj.get('is_open',0)
    lati = obj.get('latitude',None)
    longi = obj.get('longitude',None)

    attributes = obj.get('attributes',None)
    price_range = None 
    if attributes and isinstance(attributes,dict):
        cur = attributes.get('RestaurantPriceRange2',None)
        if cur is not None:
            price_range = int(cur)
    
    categories = obj.get('categories',None)
    cat_count = 0
    if categories and isinstance(categories,str):
        cur = categories.split(',')
        cat_count = len(cur)

    return (bus_id,{
        "bus_stars": stars,
        "bus_review_cnt": review_cnt,
        "bus_open": is_open,
        "bus_lati": lati,
        "bus_longi": longi,
        "bus_price_range": price_range,
        "bus_cat_count": cat_count
    })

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

def checknfeatures(l):
    # sum of total rest checkins for all slots
    obj = json.loas(l)
    bus_id = obj.get('business_id','')
    time_d = obj.get('time',{})
    total = sum(time_d.values()) if time_d else 0 
    return (bus_id,total)

def tipbus(l):
    obj = json.loads(l)
    return obj.get('business_id','')

def tipusr(l):
    # getting user id from tip
    obj = json.loads(l)
    return obj.get('user_id','')
 
def photobus(l):
    obj = json.loads(l)
    return obj.get('business_id','')

def makefv(user_id, bus_id, usr_feat, bus_feat, checkin_d, tip_bus_d, tip_usr_d, photo_d, train_u_avg, train_b_avg, g_avg):
    # user and business pair
    uf = usr_feat.get(user_id,{})
    bf = bus_feat.get(bus_id,{})

    u_avg = uf.get("user_avg_stars", g_avg)
    if u_avg is None:
        u_avg = g_avg 
    
    user_rev_cnt = uf.get('user_review_cnt',0)
    user_use = uf.get("user_use",0)
    user_funny = uf.get("user_funny",0)
    user_cool = uf.get("user_cool",0)
    user_fans = uf.get("user_fans",0)
    user_cursum = uf.get('user_cur_sum',0)
    user_friends = uf.get('user_friend_cnt',0)
    user_years = uf.get('user_yelp_years',0)
    user_elite = uf.get('user_elite_count',0)

    b_stars = bf.get('bus_stars',g_avg)
    if b_stars is None:
        b_stars = g_avg
    bus_rev_cnt = bf.get('bus_review_cnt',0)
    bus_open = bf.get('bus_open',1)
    bus_lat = bf.get('bus_lati',0)
    if bus_lat is None:
        bus_lat = 0 
    bus_lon = bf.get('bus_longi',0)
    if bus_lon is None:
        bus_lon = 0 
    
    bus_price = bf.get('bus_price_range',2)
    if bus_price is None:
        bus_price = 2 
    bus_cats = bf.get('bus_cat_count',0)

    chk_cnt = checkin_d.get(bus_id,0)
    tip_bus = tip_bus_d.get(bus_id,0)
    tip_usr = tip_usr_d.get(user_id,0)
    pho_cnt = photo_d.get(bus_id,0)

    # trining set averages 
    t_usr_avg = train_u_avg.get(user_id,g_avg)
    t_bus_avg =  train_b_avg.get(bus_id,g_avg)

    avg_diff = u_avg - b_stars 

    return [
        u_avg,user_rev_cnt,user_use,user_funny,user_cool,
        user_fans, user_cursum, user_friends, user_years, user_elite,
        b_stars, bus_rev_cnt, bus_open, bus_lat, bus_lon,
        bus_price, bus_cats, chk_cnt, tip_bus, tip_usr,
        pho_cnt, t_usr_avg, t_bus_avg, avg_diff
    ]

if __name__ == "__main__":
    start_time = time.time()

    folder = sys.argv[1]
    test_file = sys.argv[2]
    out_file = sys.argv[3]

    sp = SparkContext(appName='task2_2')
    sp.setLogLevel('ERROR')

    train_path = os.path.join(folder, 'yelp_train.csv')
    train_rdd = sp.textFile(train_path)
    train_head = train_rdd.first()

    data_train = train_rdd.filter(lambda x:x!=train_head).map(lambda x:x.split(',')).map(lambda x: (x[0],x[1],float(x[2])))

    # cahing the data so it wont reload everytime 
    data_train.persist()

    train_user_avg = data_train.map(lambda x: (x[0],(x[2],1))).reduceByKey(lambda a,b: (a[0]+b[0], a[1]+b[1])).mapValues(lambda x: x[0]/x[1]).collectAsMap()
    train_bus_avg = data_train.map(lambda x: (x[1], (x[2],1))).reduceByKey(lambda a,b : (a[0]+b[0], a[1]+b[1])).mapValues(lambda x: x[0]/x[1]).collectAsMap()

    rat_stats = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b: (a[0]+b[0], a[1]+b[1]))
    g_avg = rat_stats[0] / rat_stats[1]

    bus_features = sp.textFile(os.path.join(folder, "business.json")).map(busfeatures).collectAsMap()
    usr_features = sp.textFile(os.path.join(folder, "user_json")).map(usrfeatures).collectAsMap()
    checkin_d = sp.textFile(os.path.join(folder,"checkin.json")).map(checknfeatures).collectAsMap()

    tip_rdd = sp.textFile(os.path.join(folder,'tip.json'))
    tip_bus_d = tip_rdd.map(tipbus).map(lambda x:(x,1)).reduceByKey(lambda a,b: a+b).collectAsMap()
    tip_usr_d = tip_rdd.map(tipusr).map(lambda x:(x,1)).reduceByKey(lambda a,b: a+b).collectAsMap()

    photo_d = sp.textFile(os.path.join(folder, 'photo.json')).map(photobus).map(lambda x:(x,1)).reduceByKey(lambda a,b:a+b).collectAsMap()

    train_collected = data_train.collect()

    x_train = []
    y_train = []

    for i,j, stars in train_collected:
        fv = makefv(i,j,usr_features, bus_features, checkin_d, tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
        x_train.append(fv)
        y_train.append(stars)

    model = XGBRegressor(n_estimators = 300, max_epth = 6, learning_rate = 0.08, subsample = 0.8, colsample_bytree=0.8, reg_alpha=0.1,
                         reg_lambda = 1.0, seed=50)
    model.fit(x_train,y_train)

    test_rdd = sp.textFile(test_file)
    test_head = test_rdd.first()

    test_pairs = test_rdd.filter(lambda x:x!=test_head).map(lambda x:x.split(',')).map(lambda x:(x[0],x[1])).collect()

    x_test = []
    for i,j in test_pairs:
        fv = makefv(i, j, usr_features, bus_features, checkin_d, tip_bus_d, tip_usr_d, photo_d, train_user_avg, train_bus_avg, g_avg)
        x_test.append(fv)
    
    predicted = model.predict(x_test)

    # saving the file 
    with open(out_file, 'w') as f:
        f.write("user_id, business_id, prediction\n")
        for i in range(len(test_pairs)):
            pred = max(1.0, min(5.0, float(predicted[i])))
            f.write(f"{test_pairs[i][0]},{test_pairs[i][1]},{pred}\n")
    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
    sp.stop()




    #     u_avg = uf.get("user_avg_stars", g_avg)
    
    # if u_avg is None:
    #     u_avg = g_avg 
    
    # user_rev_cnt = uf.get('user_review_cnt',0)
    # user_use = uf.get("user_use",0)
    # user_funny = uf.get("user_funny",0)
    # user_cool = uf.get("user_cool",0)
    # user_fans = uf.get("user_fans",0)
    # user_cursum = uf.get('user_cur_sum',0)
    # user_friends = uf.get('user_friend_cnt',0)
    # user_years = uf.get('user_yelp_years',0)
    # user_elite = uf.get('user_elite_count',0)

    # b_stars = bf.get('bus_stars',g_avg)
    
    # if b_stars is None:
    #     b_stars = g_avg
    # bus_rev_cnt = bf.get('bus_review_cnt',0)
    # bus_open = bf.get('bus_open',1)
    # bus_lat = bf.get('bus_lati',0)
    # if bus_lat is None:
    #     bus_lat = 0 
    # bus_lon = bf.get('bus_longi',0)
    # if bus_lon is None:
    #     bus_lon = 0 
    
    # bus_price = bf.get('bus_price_range',2)
    # if bus_price is None:
    #     bus_price = 2 
    # bus_cats = bf.get('bus_cat_count',0)

    # chk_cnt = checkin_d.get(bus_id,0)
    # tip_bus = tip_bus_d.get(bus_id,0)
    # tip_usr = tip_usr_d.get(user_id,0)
    # pho_cnt = photo_d.get(bus_id,0)

    # # trining set averages 
    # t_usr_avg = train_u_avg.get(user_id,g_avg)
    # t_bus_avg =  train_b_avg.get(bus_id,g_avg)

    # avg_diff = u_avg - b_stars