        # merging cs with d 
        if r==4:
            d_centroids={}
            d_vars={}
            for cid,clust in d.items():
                cent,var=get_centroid_var(clust)
                d_centroids[cid]=cent
                ds_vars[cid]=var
            cs_ids=list(cs.keys())
            for cs_id in cs_ids:
                cs_cent = cs[cs_id]['SUM']/cs[cs_id]['N']
                best_ds_id=-1
                best_dist=thresh
                for ds_id in d_centroids:
                    dist=maha_distance(cs_cent,d_centroids[ds_id],d_vars[ds_id])
                    if dist<best_dist:
                        best_dist=dist
                        best_ds_id=ds_id
                    if best_ds_id!=-1:
                        d[best_ds_id]['N']=d[best_ds_id]['N']+cs[cs_id]['N']
                        d[best_ds_id]['SUM']=d[best_ds_id]['SUM']+cs[cs_id]['SUM']
                        d[best_ds_id]['SUMSQ']=d[best_ds_id]['SUMSQ']+cs[cs_id]['SUMSQ']
                        for p_idx in cs[cs_id]['points']:
                            assign[p_idx]=best_ds_id
                        del cs[cs_id]
                        d_centroids[best_ds_id],d_vars[best_ds_id]=get_centroid_var(d[best_ds_id])
        
        num_ds_pts = sum(c['N'] for c in d.values())
        num_cs_clusters=len(cs)
        num_cs_pts=sum(c['N'] for c in cs.values())
        num_rs_pts=len(rs_pts)
        rounds.append((num_ds_pts,num_cs_clusters,num_cs_pts,num_rs_pts))
    
    for i,j in cs.items():
        for k in j['points']:
            assign[k]=-1
    
    for orig,_ in rs_pts:
        assign[orig]=-1
    
    # output write
    with open(out_file,'w') as f:
        f.wite("The intermediate results:\n")
        for i,(ds_n,cs_c,cs_n,rs_n) in enumerate(rounds):
            f.write(f"Round {i+1}: {ds_n},{cs_c},{cs_n},{rs_n}\n")
        f.write("\n")
        f.write("The clustering results:\n")
        for orig in sorted(assign.keys()):
            f.write(f"{orig},{assign[orig]}\n")
    end_time=time.time()
    print(f"Duration: {end_time-start_time}")
