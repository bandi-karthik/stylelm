import sys 
import time 
import random
from blackbox import BlackBox

size = 100 

if __name__ == "__main__":
    start_time = time.time()
    inp_file=sys.argv[1]
    stream_size = int(sys.argv[2])
    asks_cnt = int(sys.argv[3])
    out_file = sys.argv[4]

    # from the prof hint using the seed as 553 
    random.seed(553)

    bx=BlackBox()

    reservoir = []
    seq = 0
    ans = []

    for i in range(asks_cnt):
        stream_users =bx.ask(inp_file,stream_size)
        for u in stream_users:
            seq = seq+1 
            if seq<=size:
                # taking only 100 users, as the assignments says memeory assumption is 100 only
                reservoir.append(u)
            else:
                prob = random.random()
                if prob< (size/seq):
                    idx = random.randint(0,size-1)
                    reservoir[idx]=u
        
        # showin tthe currnt reservoir 
        ans.append((seq,reservoir[0],reservoir[20],reservoir[40],reservoir[60],reservoir[80]))

    # output wirte
    with open(out_file,'w') as f:
        f.write("seqnum,0_id,20_id,40_id,60_id,80_id\n")

        for seq,id_0,id_20,id_40,id_60,id_80 in ans:
            f.write(f"{seq},{id_0},{id_20},{id_40},{id_60},{id_80}\n")
    end_time =time.time()
    print(f"Duration: {end_time-start_time}")
