import sys 
import time 
import binascii
import statistics
from blackbox import BlackBox

hash_params = [(1,3,104729),(2,5,104743),(3,7,104759),(5,11,104761),(7,13,104773),(11,17,104779),
               (13,19,104789),(17,23,104801),(19,29,104803),(23,31,104827),(29,37,104831),(31,41,104833),(37,43,104837),
               (41,47,104849),(43,53,104851),(47,59,104857),(53,61,104859),(59,67,104861),(61,71,104879),(67,73,104891)]

num_hashes = len(hash_params)
num_grps = 4 # I use these grps for median avgs 
size = int(num_hashes/num_grps)

def myhashs(s):
    # same as task 1 i convert the user id str to hex 
    user_int = int(binascii.hexlify(s.encode('utf8')),16)
    ans = []
    for a,b,p in hash_params:
        h = (a* user_int +b)%p
        ans.append(h)
    return ans 

def trailing_0s(n):
    if n==0:
        return 0 
    cnt = 0 
    while n&1 == 0:
        cnt = cnt + 1 
        n >>=1
    return cnt
if __name__ == "__main__":
    start_time = time.time()
    inp_file = sys.argv[1]
    stream_size=int(sys.argv[2])
    ask_cnt = int(sys.argv[3])
    out_file = sys.argv[4]

    bx=BlackBox()
    ans = []

    for t in range(ask_cnt):
        stream_users = bx.ask(inp_file,stream_size)

        actual_u = len(set(stream_users))

        max_zeros = [0]*num_hashes 

        for i in stream_users:
            hashes = myhashs(i)
            for j in range(num_hashes):
                trail_zero = trailing_0s(hashes[j])
                if trail_zero>max_zeros[j]:
                    max_zeros[j] = trail_zero
        
        est = [2**max_zeros[i] for i in range(num_hashes)]

        # splititng into grps , with avg of each grp and median 
        grp_avgs = []
        for i in range(num_grps):
            start=i*size
            end=start+size
            grp=est[start:end]
            avg=sum(grp)/len(grp)
            grp_avgs.append(avg)

        final = int(statistics.median(grp_avgs))
        ans.append((t,actual_u, final))
    
    # file write 
    with open(out_file,'w') as f:
        f.write("Time,Ground Truth,Estimation\n")
        for t,act,e in ans:
            f.write(f"{t},{act},{e}\n")
    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
