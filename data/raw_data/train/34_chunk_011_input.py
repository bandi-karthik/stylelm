def train_smote_balanced_classifier():
    sample_smote = SMOTE(random_state=len(df_train))
    x_train_smote, y_train_smote = sample_smote.fit_resample(x_train_normal, y_train_normal)
    xgb_class(x_train_smote, y_train_smote, x_test_normal, y_test_normal)
    print('average of probabailties is =', np.mean([0.1, 0.15, 0.2, 0.2, 0.55, 0.6, 0.6, 0.65, 0.7, 0.75]))
    x1 = [3, 2, 4, 1, 2, 4, 4]
    x2 = [4, 2, 4, 4, 1, 3, 1]
    y = ['red', 'red', 'red', 'red', 'blue', 'blue', 'blue']
    sns.scatterplot(x=x1, y=x2, hue=y, palette=['red', 'blue'])
    plt.show()
    seperate_line = []
    for i in range(len(x1)):
        seperate_line.append(abs(x1[i] - 0.5))
    sns.scatterplot(x=x1, y=x2, hue=y, palette=['red', 'blue'])
    plt.plot(x1, seperate_line, label='Hyperplane')
    plt.scatter(x1, seperate_line)
    plt.legend()
    plt.show()
    sns.scatterplot(x=x1, y=x2, hue=y, palette=['red', 'blue'])
    plt.plot(x1, seperate_line, label='Hyperplane')
    plt.scatter(x1, seperate_line)
    plt.plot(x1, [i + 0.5 for i in seperate_line], label='Margin')
    plt.plot(x1, [i - 0.5 for i in seperate_line], label='Margin')
    sv_1 = [2, 2, 4, 4]
    sv_2 = [2, 1, 4, 3]
    plt.scatter(sv_1, sv_2, marker='>', c='black', label='support vecotrs')
    plt.legend()
    plt.show()
    sns.scatterplot(x=x1, y=x2, hue=y, palette=['red', 'blue'])
    plt.plot(x1, [i * 1.1 for i in seperate_line], label='Hyperplane')
    plt.legend()
    plt.show()
    sns.scatterplot(x=x1, y=x2, hue=y, palette=['red', 'blue'])
    sns.scatterplot(x=[2.5], y=[1], c='red')
    plt.show()


train_smote_balanced_classifier()
