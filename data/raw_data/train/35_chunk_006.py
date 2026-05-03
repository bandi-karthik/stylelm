# plotting the values
plt.figure(figsize=(10,8))
plt.plot(k_values,si_values)
plt.xlabel('K values')
plt.ylabel('Si values')
plt.show()

# function to get the majority labels and scores 

x_kmeans = df.iloc[:,:-4]
y_kmeans = df[['Family','Genus','Species']]

def monte_majority(simulate,score=False,avg_score=False):
    avg_hamm_dist = []
    avg_hamm_loss = []
    avg_hamm_score = []
    for i in range(simulate):
        
        # using the best k to build the k means 
        x_cluster = copy.deepcopy(x_kmeans)
        y_cluster = copy.deepcopy(y_kmeans)

        best_kmeans = KMeans(n_clusters=best_k,random_state=i+1)
        best_kmeans_labels = best_kmeans.fit_predict(x_cluster)
        #print(list(best_kmeans_labels))

        y_cluster['cluster_id'] = best_kmeans_labels

        hamm_dist = 0
        hamm_loss = 0
        hamm_score = 0

        majority = {}
        
        for j in range(best_k):
            cluster_df = y_cluster[y_cluster['cluster_id']==j]
            majority[j] = [str(cluster_df['Family'].mode().iloc[0]) , str(cluster_df['Genus'].mode().iloc[0]) , str(cluster_df['Species'].mode().iloc[0])]

        majority_labels = pd.DataFrame(majority).T 
        majority_labels.reset_index(inplace=True)
        majority_labels.columns = ['cluster_id','family_majority','genus_majority','species_majority']
        #print(y_cluster.columns)

        if score==True:
            y_cluster = pd.merge(left=y_cluster, right=majority_labels,how='inner',on='cluster_id')
            #display(y_cluster)
            # y_true = y_cluster[['Family','Genus','Species']]
            # y_pred = y_cluster[['family_majority','genus_majority','species_majority']]

            for idx in y_cluster.index:
                if y_cluster.loc[idx]['Family'] != y_cluster.loc[idx]['family_majority']:
                    hamm_dist = hamm_dist + 1

                if y_cluster.loc[idx]['Genus'] != y_cluster.loc[idx]['genus_majority']:
                    hamm_dist = hamm_dist + 1

                if y_cluster.loc[idx]['Species'] != y_cluster.loc[idx]['species_majority']:
                    hamm_dist = hamm_dist + 1   

            hamm_dist = hamm_dist / len(y_cluster)
            hamm_loss = hamm_dist / (3) # as I have 3 labels , already normalised in ham_dist with len(y_clusters)

            hamm_score = 1 - hamm_loss

            if avg_score ==False:
                print('------------------------')
                print(f'For run = {i+1} the majority label of clusters as follows...')
                print()
                display(majority) 
                print()
                print('Hamming Distance is =', hamm_dist)
                print('Hamming Loss is =', hamm_loss)
                print('Hamming score is =', hamm_score)
                print()
                
        # print('Hamming distance is=', hamm_dist)
        # print('Hamming Loss is =', hamm_loss)
        # print('Hamming Score is =', hamm_score)

        avg_hamm_dist.append(hamm_dist)
        avg_hamm_score.append(hamm_score)
        avg_hamm_loss.append(hamm_loss)
    
    
    print('Average Hamming Distance is =', np.mean(avg_hamm_dist))
    print('Average Hamming Loss is =', np.mean(avg_hamm_loss))
    print('Average Hamming score is =', np.mean(avg_hamm_score))
    print('Standard Deviation is =', np.std(avg_hamm_dist))


    

# checking the majority label
monte_majority(50,score=True)

monte_majority(50,score=True,avg_score=True)
