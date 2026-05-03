import sys 
import time
from collections import deque 
from pyspark import SparkContext

#  all the usser pairs from busines usr list
def gen_pairs(users):

    user = sorted(list(users))
    n = len(user)
    result = []
    for i in range(n):
        for j in range(i+1,n):
            result.append(((user[i], user[j]), 1))
    return result 

# cmgnfrom bottom to up to cal the betweeness credits score
def bfs_creds(graph_val, root):

    level = {root:0}
    num_sp = {root:1.0}
    parents = {root:[]}
    queue = deque([root])
    order = []


    while queue:
        node = queue.popleft()
        order.append(node)
        cur_level = level[node]
        for i in graph_val.get(node,set()):
            if i not in level:
                level[i] = cur_level+1
                num_sp[i] = 0.0 
                parents[i] = []
                queue.append(i)
            if level[i]==cur_level + 1:
                num_sp[i] = num_sp[i]+ num_sp[node]
                parents[i].append(node)

    credit = {}
    for i in order:
        credit[i] = 1.0 
    credit[root] = 0.0 

    edge_credits = []

    for i in reversed(order):
        for j in parents.get(i,[]):

            k = credit[i]*(num_sp[j]/ num_sp[i])
            edge_key = tuple(sorted([i,j]))
            edge_credits.append((edge_key,k))
            credit[j] = credit[j]+k 

    return edge_credits

def calc_betweenness_spark(sc,graph,nodes):
    graph_broad = sc.broadcast(graph)
    nodes_rdd = sc.parallelize(nodes, max(1, len(nodes)//10))

    def bfs_from_root(root):
        return bfs_creds(graph_broad.value,root)
    
    betweenness = nodes_rdd.flatMap(bfs_from_root).reduceByKey(lambda a,b:a+b).mapValues(lambda x:x/2.0).collectAsMap()

    graph_broad.unpersist() # removing the cache load
    return betweenness

def calc_betweenness_local(graph,nodes):
    total = {}
    for i in nodes:
        credits = bfs_creds(graph,i)
        for j, val in credits:
            total[j] = total.get(j,0.0)+val 
    
    for edge in total:
        total[edge] = total[edge]/2.0 # as per prof notes I am dividng this by 2 because it is undirected graphthe edge count is twice 

    return total 

# getng the connected components in breadth first search 
def find_communities(graph, nodes):
    visited = set()
    communitites = []
    for i in nodes:
        if i not in visited:
            component = []
            q = deque([i])
            visited.add(i)
            while q:
                cur = q.popleft()
                component.append(cur)
                for neigh in graph.get(cur,set()):
                    if neigh not in visited:
                        visited.add(neigh)
                        q.append(neigh)
            communitites.append(sorted(component))
    return communitites

def calc_modulatiy(communities, cur_graph,orig_degrees,m):
    # using modularity for mula given in the assignemtn 
    q = 0.0 

    for c in communities:
        comm_set = set(c)
        for i in c:
            k_i = orig_degrees[i]
            for j in c:
                k_j = orig_degrees[j]
                a_ij = 1  if j in cur_graph.get(i,set()) else 0 
                q = q + a_ij - (k_i*k_j)/ (2.0*m)
    return q/ (2.0*m)

if __name__ == "__main__":
    start_time = time.time()
    threshold = int(sys.argv[1])
    inp_file = sys.argv[2]
    btw_out_file = sys.argv[3]
    comm_out_file = sys.argv[4]

    sp = SparkContext(appName='task2')
    sp.setLogLevel("ERROR")

    # inpt file read
    rdd = sp.textFile(inp_file)
    header = rdd.first()
    data = rdd.filter(lambda x:x!=header).map(lambda x:x.split(','))

    pair_counts = data.map(lambda x:(x[1],x[0])).groupByKey().flatMap(lambda x: gen_pairs(x[1])).reduceByKey(lambda a,b:a+b).filter(lambda x:x[1]>=threshold)
    edge_list = pair_counts.map(lambda x:x[0]).collect()


    # bulding the adjactent list graph
    graph = {}
    for i,j in edge_list:
        if i not in graph:
            graph[i] = set()
        if j not in graph:
            graph[j] = set()
        graph[i].add(j)
        graph[j].add(i)

    nodes = sorted(graph.keys())
    m = len(edge_list)

    orig_degrees = {}
    for nd in nodes:
        orig_degrees[nd] = len(graph[nd])
    
    betweeness = calc_betweenness_spark(sp,graph,nodes) 
    btw_sorted = sorted(betweeness.items(), key=lambda x: (-x[1], x[0]))

    with open(btw_out_file,'w') as f:
        for edge,val in btw_sorted:
            f.write(f"('{edge[0]}', '{edge[1]}'),{round(val,5)}\n")
    
    # creatign anew graph from grap

    cur_graph = {}
    for nd in graph:
        cur_graph[nd] = set(graph[nd])

    best_mod = -1.0
    best_comm = None 

    while True:
        edge_count = sum(len(i) for i in cur_graph.values())//2
        if edge_count == 0:
            break 
        
        cur_btw = calc_betweenness_local(cur_graph,nodes)

        if not cur_btw:
            break 
    
        max_btw = max(cur_btw.values()) # max value of the betweeness score 

        edges_remove = [i for i,j in cur_btw.items() if j==max_btw]

        for i,j in edges_remove:
            if j in cur_graph.get(i,set()):
                cur_graph[i].discard(j)
            if i in cur_graph.get(j,set()):
                cur_graph[j].discard(i)

        communities = find_communities(cur_graph,nodes)

        modularity = calc_modulatiy(communities,cur_graph,orig_degrees,m)

        if modularity>best_mod:
            best_mod =modularity
            best_comm = communities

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

     

