    if best_comm is None:
        best_comm = [[i] for i in nodes]

    best_comm.sort(key=lambda x:(len(x),x[0]))

    with open(comm_out_file,'w') as f:
        for c in best_comm:
            line = ', '.join(["'"+uid+"'" for uid in c])
            f.write(line+'\n')

    end_time = time.time()
    print(f"Duration: {end_time-start_time}")
    sp.stop() 
