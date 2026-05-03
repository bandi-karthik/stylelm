import sys
import time
import random
from pyspark import SparkContext

def next_prime(n):
    cur = n+1
    while True:
        is_prime = True
        if cur<2:
            is_prime = False
        else:
            end_range = int(cur**0.5)+1
            for i in range(2,end_range):
                if cur%i==0:
                    is_prime = False 
                    break 
        if is_prime:
            return cur 
        cur = cur + 1 

def sig_matrix(user_idx, hash_p,prime_val, num_hashes): # this builds the signature matrix 
    matrix = {}
    for i,j in user_idx.items():
        cur = [float('inf')]* num_hashes
        for u in j:
            for k in range(num_hashes):
                a,b = hash_params[k]
                hash = (a*u + b)% prime_val 
                if hash < cur[k]:
                    cur[k] = hash 
        matrix[i] = cur
    
    return matrix


def LSH(sig_matrix, total_bands, rows_per_band):
    cur = set() # to store the cadidates using set

    for b in range(total_bands):
        start = b*rows_per_band
        end = start + rows_per_band

        buckets = {}
        for i,j in sig_matrix.items():
            check = tuple(j[start:end])
            buckets.setdefault(check,[]).append(i) # creating the new entieres and add to the old entries to the dict

        for k in buckets.values():
            if len(k) > 1:
                for i in range(len(k)):
                    for  j in range(i+1, len(k)):
                        if k[i]<k[j]:
                            pair_ans = (k[i],k[j])
                        else:
                            pair_ans = (k[j],k[i])
                        cur.add(pair_ans)
    return cur

def jaccard(a,b):
    intersect = (a&b)
    uni = (a|b)
    len_1 = len(intersect)
    len_2 = len(uni)
    if len_2 == 0:
        return 0.0
    return len_1/len_2
        
if __name__=="__main__":
    start_time = time.time()

    inp_file = sys.argv[1]
    out_file = sys.argv[2]

    sp = SparkContext(appName = 'task1')
    sp.setLogLevel('ERROR')

    rdd = sp.textFile(inp_file)
    header = rdd.first()

    data = rdd.filter(lambda x:x!=header).map(lambda x:x.split(','))

    # mapping each user to a distinct number 
    user_idx = data.map(lambda x:x[0]).distinct().zipWithIndex().collectAsMap()
    new = len(user_idx)

    # removing shuffle with broadcast 
    user_idx_broad = sp.broadcast(user_idx)

    business_user_idx = data.map(lambda x: (x[1], user_idx_broad.value[x[0]])).groupByKey().mapValues().mapValues(lambda x:set(x)).collectAsMap()

    # as given in the homework, to get the similarity of >=0.5, I will use the below values
    total_hashes = 50
    total_bands = 25
    rows_per_band = 2 
    # the values give me a P values of approax 0.99

    prime_val = next_prime(new)

    random.seed(50) # using random fixed seed so the output will alawys be the same

    hash_params = []
    for i in range(total_hashes):
        a = random.randint(1, prime_val-1)
        b = random.randint(0,prime_val-1)
        hash_params.append((a,b))

    signature_matrix = sig_matrix(business_user_idx, hash_params, prime_val, total_hashes)

    candidates = LSH(sig_matrix, total_bands, rows_per_band)

    ans = []
    for i,j in candidates:
        pre_ans_simmilarity = jaccard(business_user_idx[i], business_user_idx[j])
        if pre_ans_simmilarity>=0.5: # as per given in the homework 
            ans.append((i,j,pre_ans_simmilarity))

    
    ans.sort(key=lambda x:(x[0], x[1]))

    with open(out_file, 'w') as f:
        f.write("business_id_1, business_id_2, similarity\n")
        for i,j,s in ans:
            f.write(f"{i},{j},{s}\n")
    end_time = time.time()
    
    print(f"Duration: {end_time-start_time}")
    sp.stop()
    