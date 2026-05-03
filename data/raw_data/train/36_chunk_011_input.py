def train_support_vector_classifiers():
    k_means_spectral_model(type='train', run='kmeans')
    k_means_spectral_model(type='test', run='kmeans')
    k_means_spectral_model(find_gamma=True)
    k_means_spectral_model(type='train', run='spectral', best_gamma=0.01)
    k_means_spectral_model(type='test', run='spectral', best_gamma=0.01)
    print('Stats for supervised')
    l1_svc(best_c=[0.1], stats=True)
    print()
    print('Stats for semisupervised')
    semi_svc(best_c=[0.1], stats=True)
    print()
    print('Stats for unsupervised Kmeans Training')
    k_means_spectral_model(type='train', run='kmeans', stats=True)
    print()
    print('Stats for unsupervised Kmeans Testing')
    k_means_spectral_model(type='test', run='kmeans', stats=True)
    print()
    print('Stats for unsupervised Spectral Training')
    k_means_spectral_model(type='train', run='spectral', best_gamma=0.01, stats=True)
    print()
    print('Stats for unsupervised Spectral Testing')
    k_means_spectral_model(type='test', run='spectral', best_gamma=0.01, stats=True)
    df = pd.read_csv('../data/data_banknote_authentication.txt', header=None, names=['feature_1', 'feature_2', 'feature_3', 'feature_4', 'class'])
    df.shape
    random = np.random.choice(1372, 472, replace=False)
    df_test = df.iloc[random]
    df_test.reset_index(drop=True, inplace=True)
    df_train = df.iloc[~df.index.isin(random)]
    df_train.reset_index(drop=True, inplace=True)


train_support_vector_classifiers()
