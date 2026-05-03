
    #using the implementation details as given in the assignment by prof 

    chunk_posi = permut[:chunk_size]
    chunk_data = data[chunk_posi]
    chunk_orig_idx = idx[chunk_posi]

    larger_k = 5*no_of_clust
    km1 = KMeans(n_clusters=larger_k, random_state=42,n_init=3).fit(chunk_data)
    labels1 = km1.labels_

    res_pts=[]
    keep_mask = np.ones(len(chunk_data),dtype=bool)
    for c in range(larger_k):
        members = np.where(labels1==c)[0]
        if len(members)==1:
            m=members[0]
            res_pts.append((chunk_orig_idx[m],chunk_data[m]))
            keep_mask[m]=False 
    
    rest_data = chunk_data[keep_mask]
    rest_orig_idx=chunk_orig_idx[keep_mask]

    km2=KMeans(n_clusters=no_of_clust,random_state=42,n_init=3).fit(rest_data)
    labels2=km2.labels_

    d={}
    assign={}
    for c in range(no_of_clust):
        members=np.where(labels2==c)[0]
        if len(members)==0:
            continue
        pts=rest_data[members]
        d[c]={'N':len(pts),
              'SUM':np.sum(pts,axis=0),
              'SUMSQ':np.sum(pts*pts,axis=0)}
        for m in members:
            assign[rest_orig_idx[m]]=c 
    
    cs={}
    new_rs={}
    next_cs_id=0
    if len(res_pts)>=larger_k:
        rs_data_arr=np.array([p[1] for p in rs_pts])
        rs_idx_arr=np.array(p[0] for p in res_pts)
        km3=KMeans(n_clusters=larger_k,random_state=42,n_init=3).fit(rs_data_arr)
        labels3=km3.labels_

        for c in range(larger_k):
            members=np.where(labels3==c)[0]
            if len(members)==1:
                m=members[0]
                new_rs.append((rs_idx_arr[m],rs_data_arr[m]))
            elif len(members)>1:
                pts=rs_data_arr[members]
                cs[next_cs_id]={'N':len(pts),
                                'SUM':np.sum(pts,axis=0),
                                'SUMSQ':np.sum(pts*pts,axis=0),
                                'points':[rs_idx_arr[m] for m in members]}
                next_cs_id = next_cs_id+1
            rs_pts =new_rs 
    
    num_d_pts=sum(c['N'] for c in d.values())
    num_cs_clusters=len(cs)
    num_cs_pts=sum(c['N'] for c in cs.values())
    num_rs_pts=len(rs_pts)
    rounds=[(num_d_pts,num_cs_clusters,num_cs_pts,num_rs_pts)]
