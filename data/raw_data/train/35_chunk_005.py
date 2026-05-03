# using the same sclae as the above 
penalty_scale = np.logspace(-1,2,20)
# scaled the data for faster converge
linearsvc(penalty_scale,scale=True)

# Using smote top upsample the data
linearsvc(penalty_scale,scale=True,smote=True)

results_df = pd.DataFrame(results).T
results_df.columns = ['Average scores']
results_df

# building the k means model

k_values = []
si_values = []
x_kmeans = df.iloc[:,:-4]
y_kmeans = df[['Family','Genus','Species']]

for k in range(2,51): # starting from 2 as using silohoute analysis and cluster 1 is anyhow full data
    k_values.append(k)
    
    model_kmeans = KMeans(n_clusters=k,random_state=42)
    model_kmeans.fit(x_kmeans)
    label = model_kmeans.predict(x_kmeans)
    si = silhouette_score(x_kmeans,label)

    si_values.append(float(si))

# maximum silhouette is the best k value 

best_k = k_values[np.argmax(si_values)]

print()
print('Best K found using silhouette is =', best_k)
print()
