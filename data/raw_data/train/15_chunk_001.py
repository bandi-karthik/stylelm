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
