    # saving the file 
    with open(out_file, 'w') as f:
        f.write("user_id, business_id, prediction\n")
        for i in range(len(test_pairs)):
            pred = max(1.0, min(5.0, float(predicted[i])))
            f.write(f"{test_pairs[i][0]},{test_pairs[i][1]},{pred}\n")
    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
    sp.stop()
