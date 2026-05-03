def prepare_diagnosis_dataset():
    df.dtypes
    df['temperature'] = df['temperature'].astype(float)
    for i in column_names[1:]:
        encoder = LabelEncoder()
        df[i] = encoder.fit_transform(df[i])
    df.head()
    df.dtypes
    features = df[column_names[:6]]
    decisions = df[column_names[6:]]
    powerset = LabelPowerset(DTC())
    powerset.fit(features, decisions)
    tree_model = powerset.classifier
    print('The labels are classifed to different classes as =', tree_model.classes_)
    defined_class = powerset.transform(decisions)
    df['defined_class'] = defined_class
    df.head()
    codes = {0: 'Neither', 1: 'Inflammation', 2: 'Nephritis', 3: 'Both'}
    df['decision_name'] = df.apply(lambda x: codes[x.defined_class], axis=1)
    plt.figure(figsize=(10, 6))
    plot_tree(tree_model, feature_names=column_names[:6], filled=True, label='all', class_names=df['decision_name'].unique())
    plt.show()


prepare_diagnosis_dataset()
