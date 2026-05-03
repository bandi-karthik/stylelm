def create_plots():
    df_train.isna().sum()
    df_test.isna().sum()
    df_train.shape
    df_test.shape
    df_cv = {}
    for i in df_train.columns:
        if i != 'class':
            cv = np.std(df_train[i]) / np.mean(df_train[i])
            df_cv[i] = [cv]
    df_cv = pd.DataFrame(df_cv).T
    df_cv.columns = ['cv_value']
    df_cv
    print('Feture correlations are as below')
    print()
    df_train[df_cv.index].corr().style
    plt.figure(figsize=(40, 40))
    plt.title('Correlation Plot')
    sns.heatmap(df_train[df_cv.index].corr())
    plt.show()
    df_cv = df_cv.sort_values(by='cv_value', ascending=False)
    df_cv_top = df_cv.head(round(np.sqrt(170)))
    df_cv_top
    df_cv_top.shape
    sns.pairplot(data=df_train[df_cv_top.index].sample(1000))
    plt.show()


create_plots()
