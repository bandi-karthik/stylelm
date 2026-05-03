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
