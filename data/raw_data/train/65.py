import sys
import time
import math
from pyspark import SparkContext

def pearson_sim(rating1, rating2, co_users, avg1, avg2):
    n = len(co_users)

    if n<2:
        return 0.0


    num = 0.0
    denom1 = 0.0
    denom2 = 0.0 

    for i in co_users:
        diff1 = rating1[i] - avg1 
        diff2 = rating2[i] - avg2
        num = num + (diff1*diff2)
        denom1 = denom1 + (diff1*diff1)
        denom2 = denom2 + (diff2*diff2)
    
    if denom1 == 0 or denom2 == 0:
        return 0.0

    new_denom = (denom1**0.5) * (denom2**0.5)
    return num / new_denom



def rating(user_id, business_id, user_bus, bus_user, bus_user_unique, user_avg, bus_avg, ans_avg): # will use this to predict the rating for a user and business pair 
    
    user_exists = user_id in user_bus 
    bus_exists = business_id in bus_user
    
    b_u = user_avg.get(user_id, ans_avg)
    b_i = bus_avg.get(business_id, ans_avg)
    base = b_u + b_i - ans_avg
    


    if not user_exists and not bus_exists:
        return base # if nothing is there , just returning the last answer 
    
    if not user_exists:
        return b_i
    if not bus_exists:
        return b_u
    
    user_rated_business = user_bus[user_id]
    target_business = bus_user_unique[business_id]

    # will append the sim, rating 
    same = []
    target_biz_avg = bus_avg.get(business_id, ans_avg)
    
    for i,r in user_rated_business.items():
        if i==business_id:
            continue 
        
        if i not in bus_user_unique:
            continue
        
        co_users = target_business & bus_user_unique[i]
        
        if len(co_users)<2:
            neigh_avg = bus_avg.get(i,ans_avg)
            if neigh_avg!=0:
                sim = float(target_biz_avg/neigh_avg)
                
                if 0<sim and sim<1:
                    same.append((sim,r))
            continue
            
        avg1 = target_biz_avg
        avg2 = bus_avg.get(i,ans_avg)
        
        sim = pearson_sim(bus_user[business_id], bus_user[i], co_users, avg1, avg2)
        
        if 0<sim<1:
            same.append((sim,r))
        elif sim>=1:
            same.append((1.0/sim,r))
            
    if not same:
        return base 
    
    same.sort(key = lambda x:-x[0])
    top = same[:30]
    
    w_sum = 0.0
    w_tot = 0.0
    
    for i,j in top:
        w_sum = w_sum + (i*j)
        w_tot = w_tot + abs(i)
        
    
    if w_tot ==0:
        return base 
    
    final_ans = w_sum/w_tot
    return max(1.0, min(5.0, final_ans))

    

if __name__ == '__main__':
    start_time = time.time()

    train = sys.argv[1]
    test = sys.argv[2]
    output = sys.argv[3]

    sp = SparkContext(appName='task2_1')
    sp.setLogLevel('ERROR')

    train_rdd = sp.textFile(train)
    train_head = train_rdd.first()

    data_train = train_rdd.filter(lambda x: x!=train_head).map(lambda x:x.split(',')).map(lambda x:(x[0], x[1], float(x[2])))

    # cashing the dataset so that it will save time by skiping the reload everytime 
    data_train.persist()

    user_bus_dict = data_train.map(lambda x: (x[0], (x[1], x[2]))).groupByKey().mapValues(lambda x: {i:j for i,j in x}).collectAsMap()
    bus_user_dict = data_train.map(lambda x: (x[1], (x[0],x[2]))).groupByKey().mapValues(lambda x: {i: j for i,j in x}).collectAsMap()

    user_avg_dict =  {}
    for i,j in user_bus_dict.items():
        vals = list(j.values())
        len_val = len(vals)
        user_avg_dict[i] = sum(vals)/len_val
    
    bus_avg_dict ={}
    for i,j in bus_user_dict.items():
        vals = list(j.values())
        len_val = len(vals)
        bus_avg_dict[i] = sum(vals)/len_val 
    
    bus_user_unique = {}
    for i,j in bus_user_dict.items():
        bus_user_unique[i]= set(j.keys())
    
    rating_1 = data_train.map(lambda x: (x[2],1)).reduce(lambda a,b : (a[0]+b[0], a[1]+b[1]))
    global_ans_avg = rating_1[0]/rating_1[1]

    test_rdd = sp.textFile(test)
    test_header = test_rdd.first()

    test_pairs = test_rdd.filter(lambda x:x!=test_header).map(lambda x:x.split(',')).map(lambda x:(x[0],x[1])).collect()

    ans = []
    for i,j in test_pairs:
        predicted = rating(i,j,user_bus_dict, bus_user_dict, bus_user_unique, user_avg_dict, bus_avg_dict, global_ans_avg)
        ans.append((i,j,predicted))

    with open(output,'w') as f:
        f.write("user_id, business_id, prediction\n")
        for user_id, bus_id, pred in ans:
            f.write(f"{user_id},{bus_id},{pred}\n")
    end_time = time.time()
    print(f"Durantion: {end_time-start_time}")
    sp.stop()

