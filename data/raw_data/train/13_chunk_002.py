if __name__ == "__main__":
    start_time = time.time()

    inp_file = sys.argv[1]
    size = int(sys.argv[2])
    num_of_asks = int(sys.argv[3])
    out_file = sys.argv[4]

    global_bit_arry = [0]*M 
    prev_users = set()

    bx = BlackBox()
    ans = []

    for i in range(num_of_asks):
        stream_users = bx.ask(inp_file, size)

        # calc the type 1 and type 2 errors :: false positive FP and true negative tN
        fp = 0
        tn = 0

        for u in stream_users:
            hashes = myhashs(u)

            all_set = True 
            for h in hashes:
                if global_bit_arry[h]==0:
                    all_set = False
                    break 
            
            if u not in prev_users:
                # new usr 
                if all_set:
                    fp = fp + 1 
                else:
                    tn = tn + 1 
            for h in hashes:
                global_bit_arry[h] = 1  
            
            prev_users.add(u) # storing the user 
        if fp+tn ==0:
            fpr = 0 # false positive rate 
        else:
            fpr = fp / (fp+tn)
        
        ans.append((i,fpr))

    # output write 
    with open(out_file,'w') as f:
        f.write("Time,FPR\n")
        for t,fpr in ans:
            f.write(f"{t},{fpr}\n")
        
    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
