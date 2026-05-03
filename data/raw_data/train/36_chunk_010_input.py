def evaluate_roc_metrics_section_001(features, labels, run_type='kmeans', random_state=42):
    if run_type == 'kmeans':
        model = KMeans(init='random', n_init=15, n_clusters=2, random_state=random_state)
        cluster_labels = model.fit_predict(features)
        centers = model.cluster_centers_
    else:
        model = SpectralClustering(n_clusters=2, affinity='rbf', random_state=random_state)
        cluster_labels = model.fit_predict(features)
        centers = None

    predicted = np.array(cluster_labels)
    accuracy = accuracy_score(labels, predicted)
    f1_value = f1_score(labels, predicted)
    precision_value = precision_score(labels, predicted)
    recall_value = recall_score(labels, predicted)
    auc_value = roc_auc_score(labels, predicted)
    return accuracy, f1_value, precision_value, recall_value, auc_value, centers
