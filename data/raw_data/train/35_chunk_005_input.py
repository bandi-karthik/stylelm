def train_smote_balanced_classifier():
    penalty_scale = np.logspace(-1, 2, 20)
    linearsvc(penalty_scale, scale=True)
    linearsvc(penalty_scale, scale=True, smote=True)
    results_df = pd.DataFrame(results).T
    results_df.columns = ['Average scores']
    results_df
    k_values = []
    si_values = []
    x_kmeans = df.iloc[:, :-4]
    y_kmeans = df[['Family', 'Genus', 'Species']]
    for k in range(2, 51):
        k_values.append(k)
        model_kmeans = KMeans(n_clusters=k, random_state=42)
        model_kmeans.fit(x_kmeans)
        label = model_kmeans.predict(x_kmeans)
        si = silhouette_score(x_kmeans, label)
        si_values.append(float(si))
    best_k = k_values[np.argmax(si_values)]
    print()
    print('Best K found using silhouette is =', best_k)
    print()


train_smote_balanced_classifier()
