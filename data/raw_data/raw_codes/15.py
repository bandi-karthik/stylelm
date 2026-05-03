import sys
import time
import numpy as np
from sklearn.cluster import KMeans

# norm difference, dist cal
def maha_distance(a,centroid, v):
    diff = a-centroid 
    return np.sqrt(np.sum((diff*diff)/(np.where(var<=0,1e-10,v))))

# I will use this for the batch ofpoints 
def maha_distance_forbatch(p,centroid,v):
    diff = p-centroid
    return np.sqrt(np.sum((diff*diff)/(np.where(var<=0,1e-10,var)),axis=1))

# I will cal the between cluster variance using the centraoidof the each of the cluster
def between_cluster_distance(c1,c2):
    cen_1 = c1["SUM"]/c1["N"]
    cen_2 = c2["SUM"]/c2["N"]
    v = c2["SUMSQ"]/c2["N"] - cen_2*cen_2
    return maha_distance(cen_1,cen_2,v)

def get_centroid_var(clust):
    cent = clust['SUM']/clust['N']
    var=clust['SUMSQ']/clust['N']-cent*cent
    return cent,var

if __name__ =="__main__":
    start_time = time.time()
    inp_file = sys.argv[1]
    no_of_clust = int(sys.argv[2])
    out_file = sys.argv[3]

    # loading data
    idx = []
    data = []
    with open(inp_file,'r') as f:
        for l in f:
            parts = l.strip().split(',')
            if not parts[0]:
                ontinue
            idx.append(int(parts[0]))
            data.append([float(x) for x in parts[2:]])
    data=np.array(data)
    idx=np.array(idx)
    total_pts=len(data)
    dim=data.shape[1]

    #usng professor hint for the threshold
    thresh = 2.0*np.sqrt(dim)
    np.random.seed(42)
    permut = np.random.permutation(total_pts)
    chunk_size = total_pts//5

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