    # geting the remaining 4 chunks
    for r in range(1,5):
        if r<4:
            chunk_posi=permut[r*chunk_size:(r+1)*chunk_size]
        else:
            chunk_positions=permut[r*chunk_size:]
        chunk_data=data[chunk_positions]
        chunk_orig_idx=idx[chunk_positions]

        d_centroids={}
        d_vars={}
        for cid,clust in d.items():
            cent,var=get_centroid_var(clust)
            d_centroids[cid]=cent
            d_vars[cid]=var 
        
        cs_centroids={}
        cs_vars={}
        for cid,clust in cs.items():
            cent,var =get_centroid_var(clust)
            cs_centroids[cid]=cent
            cs_vars[cid]=var
        
        for i in range(len(chunk_data)):
            pt=chunk_data[i]
            orig = chunk_orig_idx[i]

            #closest d cluster
            best_d_id=-1
            best_d_dist=thresh
            for cid in d_centroids:
                dist=maha_distance(pt,ds_centroids[cid],ds_vars[cid])
                if dist<best_d_dist:
                    best_d_dist=dist
                    best_d_id=cid
            if best_d_id!=-1:
                d[best_d_id]['N']=d[best_d_id]['N']+1
                d[best_ds_id]['SUM'] = d[best_ds_id]['SUM'] +pt
                d[best_ds_id]['SUBSQ']=d[best_ds_id]['SUMSQ']+(pt*pt)
                assign[orig]=best_ds_id
                ds_centroids[best_ds_id],ds_vars[best_ds_id]=get_centroid_var(d[best_ds_id])
                continue 
            best_cs_id=-1
            best_cs_dist=thresh
            for cid in cs_centroids:
                dist=maha_distance(pt,cs_centroids[cid],cs_vars[cid])
                if dist<best_cs_dist:
                    best_cs_dist=dist
                    best_cs_id=cid
            if best_cs_id!=-1:
                cs[best_cs_id]['N']=cs[best_cs_id]['N']+1
                cs[best_cs_id]['SUM']=cs[best_cs_id]['SUM']+pt
                cs[best_cs_id]['SUMSQ'] =cs[best_cs_id]['SUMSQ']+(pt*pt)
                cs[best_cs_id]['points'].append(orig)
                cs_centroids[best_cs_id],cs_vars[best_cs_id]=get_centroid_var(cs[best_cs_id])
                continue
            rs_pts.append((orig,pt))
