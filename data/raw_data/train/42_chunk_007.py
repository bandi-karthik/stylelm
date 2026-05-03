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
