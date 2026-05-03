        if len(rs_pts)>=larger_k:
            rs_data_arr=np.array([p[1] for p in rs_pts])
            rs_idx_arr =np.array([p[0] for p in rs_pts])
            kmr=KMeans(n_clusters=larger_k,random_state=42,n_init=3).fit(rs_data_arr)
            labr=kmr.labels_

            new_rs=[]
            for c in range(larger_k):
                memebers=np.where(labr==c)[0]
                if len(members)==1:
                    m=members[0]
                    new_rs.append((rs_idx_arr[m],rs_data_arr[m]))
                elif len(members)>1:
                    pts=rs_data_arr[members]
                    cs[next_cs_id]={'N':len(pts),
                                    'SUM':np.sum(pts,axis=0),
                                    'SUMSQ':np.sum(pts*pts,axis=0),
                                    'points':[rs_idx_arr[m] for m in members]}
                    next_cs_id=next_cs_id+1
                rs_pts=new_rs
        
        merged_any=True
        while merged_any and len(cs)>1:
            merged_any=False
            cs_ids=list(cs.keys())
            for i in range(len(cs_ids)):
                if merged_any:
                    break
                for j in range(i+1,len(cs_ids)):
                    id1=cs_ids[i]
                    id2=cs_ids[j]
                    if id1 not in cs or id2 not in cs:
                        continue
                    # finding the between cluster distnce 
                    d1=between_cluster_distance(cs[id1],cs[id2])
                    d2=between_cluster_distance(cs[id2],cs[id1])
                    dd=min(d1,d2)
                    if dd<thresh:
                        cs[id1]['N']=cs[id1]['N']+cs[id2]['N']
                        cs[id1]['SUM']=cs[id1]['SUM']+cs[id2]['SUM']
                        cs[id1]['SUMSQ']=cs[id1]['SUMSQ']+cs[id2]['SUMSQ']
                        cs[id1]['points']=cs[id1]['points']+cs[id2]['points']
                        del cs[id2]
                        merged_any = True
                        break
