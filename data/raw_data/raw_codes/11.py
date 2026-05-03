import sys 
import time 
from pyspark import SparkContext 
from pyspark.sql import SparkSession 
from graphframes import GraphFrame 


#  all the usser pairs from busines usr list
def gen_pairs(users):

    user = sorted(list(users))
    n = len(user)
    result = []
    for i in range(n):
        for j in range(i+1,n):
            result.append(((user[i], user[j]), 1))
    return result 

if __name__ == "__main__":
    start_time = time.time()

    threshold = int(sys.argv[1])
    inp_file = sys.argv[2]
    out_file = sys.argv[3]

    spark = SparkSession.builder.appName('task1').getOrCreate()
    sc = spark.sparkContext
    sc.setLogLevel("Error")

    # input reding 
    rdd = sc.textFile(inp_file)
    header = rdd.first()
    data = rdd.filter(lambda x:x!=header).map(lambda x:x.split(','))
    data = data.distinct() #making sure that there are no dups
 
    # usng inverted index for
    pair_counts = data.map(lambda x:(x[1],x[0])).groupByKey().flatMap(lambda x:gen_pairs(x[1])).reduceByKey(lambda a,b:a+b).filter(lambda x:x[1]>= threshold)

    edge_list = pair_counts.map(lambda x:x[0]).collect()

    node_set = set()
    edges_b = []
    for i,j in edge_list:
        node_set.add(i)
        node_set.add(j)
        edges_b.append((i,j))
        edges_b.append((j,i))
 
    # vert and edges for the graph
    vertices = spark.createDataFrame([(i,) for i in node_set],["id"])
    edges_df = spark.createDataFrame(edges_b,["src","dst"])

    # using maxiter as 5 as given in the assignment doc 
    g = GraphFrame(vertices, edges_df)
    ans = g.labelPropagation(maxIter=5) # maxiter

    comm_rdd = ans.rdd.map(lambda x: (x['label'], x['id'])).groupByKey().mapValues(lambda y:sorted(list(y)))

    communities = comm_rdd.collect()

    communities_sorted = sorted([j for i,j in communities], key = lambda x:(len(x), x[0]))

    with open(out_file,'w') as f:
        for i in communities_sorted:
            cur = ', '.join(["'"+ j + "'" for j in i])
            f.write(cur +'\n')
    end_time = time.time()
    print(f"Duration: {end_time - start_time}")
    spark.stop()
