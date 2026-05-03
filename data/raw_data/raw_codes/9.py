import sys 
import time 
import json 
import os
import math
from pyspark import SparkContext
from xgboost import XGBRegressor 

def pearson_sim(rating1, rating2, co_users, avg1, avg2):
    n = len(co_users)
    if n<2:
        return 0.0

    num=0.0
    denom1 = 0.0
    denom2 = 0.0

    for i in co_users:
        diff1 = rating1[i] - avg1 
        diff2 = rating2[i] - avg2 
        num = num + (diff1*diff2)
        
        denom1 = denom1 + (diff1*diff1)
        denom2 = denom2 + (diff2*diff2)
    
    if denom1 ==0 or denom2 == 0:
        return 0.0 

    new_denom = (denom1**0.5)*(denom2**0.5)
    return num/new_denom

def cf_rating(user_id, business_id, user_bus,bus_user, bus_user_unique, user_avg, bus_avg, ans_avg):
    user_exists = user_id in user_bus 
    bus_exists = business_id in bus_user 

    b_u = user_avg.get(user_id, ans_avg)
    b_i = bus_avg.get(business_id, ans_avg)
    base = b_u + b_i - ans_avg 

    if not user_exists and not bus_exists:
        return base, 0 
    
    if not user_exists:
        return b_i, 0 
    if not bus_exists:
        return b_u, 0 
    
    user_rated_business = user_bus[user_id]
    target_business = bus_user_unique[business_id]

    same=[]
    target_bus_avg = bus_avg.get(business_id, ans_avg)

    for i,r in user_rated_business.items():
        if i==business_id:
            continue  

        if i not in bus_user_unique:
            continue

        co_users = target_business & bus_user_unique[i]

        if len(co_users)<2:
            neigh_avg = bus_avg.get(i,ans_avg)
            if neigh_avg !=0:
                sim = float(target_bus_avg/ neigh_avg)
                if 0<sim and sim<1:
                    same.append((sim,r))
            continue

        avg1 = target_bus_avg
        avg2 = bus_avg.get(i, ans_avg)

        sim = pearson_sim(bus_user[business_id], bus_user[i], co_users, avg1, avg2)

        if  0<sim<1:
            same.append((sim,r))
        elif sim>=1:
            same.append((1.0/sim, r))
    
    if not same:
        return base,0
    
    same.sort(key = lambda x:-x[0])
    top = same[:30] # slicing the first 30 elemnts 

    w_sum = 0.0
    w_tot = 0.0

    for i,j in top:
        w_sum = w_sum + (i*j)
        w_tot = w_tot + abs(i)
    
    if w_tot ==0:
        return base,0 
    
    final_ans = w_sum/w_tot 
    return max(1.0, min(5.0, final_ans)), len(top)

def busfeatures(l):
    obj = json.loads(l)
    bus_id = obj.get('business_id','')
    stars = obj.get('stars',None)
    review_cnt = obj.get('review_count',0)

    attributes = obj.get('attributes',None)
    price_range = None 
    if attributes and isinstance(attributes,dict):
        cur = attributes.get('RestaurantsPriceRange2',None)
        if cur is not None:
            price_range = int(cur)
    
    return (bus_id, {
        "bus_stars": stars,
        "bus_review_cnt": review_cnt,
        "bus_price_range": price_range
    })

def usrfeatures(l):
    obj = json.loads(l)
    user_id = obj.get('user_id','')
    review_cnt = obj.get('review_count',None)
    avg_stars = obj.get('average_stars',None)
    use = obj.get('useful',0)
    cool = obj.get('cool',0)
    funny = obj.get('funny',0)
    fans = obj.get('fans',0)

    return (user_id, {
        "user_review_cnt": review_cnt,
        "user_avg_stars": avg_stars,
        "user_use": use,
        "user_funny": funny,
        "user_cool": cool,
        "user_fans": fans
    })

def checknfeatures(l):
    obj = json.loads(l)
    bus_id = obj.get('business_id','')
    time_d = obj.get('time',{})
    total = sum(time_d.values()) if time_d else 0
    return (bus_id, total)

def makefv(user_id, bus_id, usr_feat, bus_feat, checkin_d, g_avg):

    # am using the same features i used for the task2_2

    uf = usr_feat.get(user_id, {})
    bf = bus_feat.get(bus_id, {})

    bus_stars = bf.get('bus_stars', g_avg)
    if bus_stars is None:
        bus_stars = g_avg
    
    bus_rev_cnt = bf.get('bus_review_cnt', 0)
    bus_price = bf.get('bus_price_range',0)
    if bus_price is None:
        bus_price =0
    
    user_reviewcnt = uf.get('user_review_cnt',0)
    user_use = uf.get('user_use',0)
    user_fans = uf.get('user_fans',0)
    user_avg = uf.get('user_avg_stars', g_avg)
    user_funny = uf.get('user_funny', 0)
    user_cool = uf.get('user_cool', 0)
    chk_cnt = checkin_d.get(bus_id, 0)

    if user_avg is None:
        user_avg = g_avg 
    
    return [bus_stars, bus_rev_cnt, bus_price, user_reviewcnt, user_use, user_fans, user_avg, user_funny, user_cool, chk_cnt]


if __name__ == "__main__":
    start_time = time.time()

    folder = sys.argv[1]
    test_file = sys.argv[2]
    out_file = sys.argv[3]

    sp = SparkContext(appName='task2_3')
    sp.setLogLevel('ERROR')

    train_path = os.path.join(folder, 'yelp_train.csv')
    train_rdd = sp.textFile(train_path)
    train_head = train_rdd.first()

    data_train = train_rdd.filter(lambda x:x!=train_head).map(lambda x:x.split(',')).map(lambda x:(x[0], x[1] ,float(x[2])))

    # chachig the data so it wont consume time to reload 
    data_train.persist()

    user_bus_dict = data_train.map(lambda x:(x[0], (x[1], x[2]))).groupByKey().mapValues(lambda x: {i:j for i,j in x}).collectAsMap()
    bus_user_dict = data_train.map(lambda x: (x[1], (x[0], x[2]))).groupByKey().mapValues(lambda x: {i:j for i,j in x}).collectAsMap()

    user_avg_dict = {}
    for i,j in user_bus_dict.items():
        vals = list(j.values())
        user_avg_dict[i] = sum(vals)/ len(vals)
    
    bus_avg_dict = {}
    for i,j in bus_user_dict.items():
        vals = list(j.values())
        bus_avg_dict[i] = sum(vals)/ len(vals)
    
    bus_user_unique = {}
    for i,j in bus_user_dict.items():
        vals = list(j.values())
        bus_user_unique[i] = sum(vals)/len(vals)

    rat_stats = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b: (a[0]+b[0], a[1]+b[1]))
    #global average 
    g_avg = rat_stats[0]/rat_stats[1]

    bus_feat = sp.textFile(os.path.join(folder, "business.json")).map(busfeatures).collectAsMap()
    usr_feat = sp.textFile(os.path.join(folder, "user.json")).map(usrfeatures).collectAsMap()
    checkin_d = sp.textFile(os.path.join(folder, "checkin.json")).map(checknfeatures).collectAsMap()
    
    # xgboost model trainng
    train_collected = data_train.collect()

    x_train = []
    y_train = []

    for i,j, stars in train_collected:
        fv = makefv(i,j, usr_feat, bus_feat, checkin_d, g_avg)
        x_train.append(fv)
        y_train.append(stars)
        

    model = XGBRegressor(n_estimators = 100, max_depth=7, learning_rate =0.1, seed=50)
    model.fit(x_train, y_train)

    test_rdd = sp.textFile(test_file)
    test_head = test_rdd.first()

    test_pairs = test_rdd.filter(lambda x:x!=test_head).map(lambda x:x.split(',')).map(lambda x: (x[0], x[1])).collect()

    # prediftion using the trained model 
    x_test = []
    for i,j in test_pairs:
        fv = makefv(i,j,usr_feat, bus_feat, checkin_d, g_avg)
        x_test.append(fv)
    
    model_preds = model.predict(x_test)

    ans = []
    for idx in range(len(test_pairs)):
        uid, bid = test_pairs[idx]

        cf_pred, cf_neigh = cf_rating(uid, bid, user_bus_dict, bus_user_dict, bus_user_unique, user_avg_dict, bus_avg_dict, g_avg)

        mb_pred = max(1.0, min(5.0, float(model_preds[idx])))

        # choosing alpha based on the cf neigh i got , keeping it dynamic
        if cf_neigh==0:
            alpha = 0.05
        elif cf_neigh<5:
            alpha = 0.1
        elif cf_neigh<15:
            alpha = 0.15
        else:
            alpha = 0.2
        
        final_pred = alpha*cf_pred + (1-alpha)*mb_pred 
        final_pred = max(1, min(5.0, final_pred))

        ans.append((uid, bid, final_pred))

    # saving the file
    with open(out_file, 'w') as f:
        f.write('user_id, business_id, prediction\n')
        for user_id, bus_id, pred in ans:
            f.write(f"{user_id},{bus_id},{pred}\n")
    
    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
    sp.stop()

