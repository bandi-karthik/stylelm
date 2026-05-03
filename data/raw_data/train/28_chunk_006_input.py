def print_classification_metrics(true_labels, predicted_labels, predicted_scores):
    print()
    confusion = confusion_matrix(true_labels, predicted_labels)
    sns.heatmap(confusion, annot=True, fmt='d')
    plt.show()
    print(classification_report(true_labels, predicted_labels))
    print()
    auc_score = roc_auc_score(true_labels, predicted_scores, multi_class='ovr')
    print('Auc Score is =', auc_score)


def evaluate_models(dataset_x, dataset_y, models):
    for model_name, trained_model in models:
        print()
        print('--------------------------------------')
        print(f'Getting metrics from {model_name}')
        print('--------------------------------------')
        print()
        prediction_scores = trained_model.predict(dataset_x)
        print_classification_metrics(np.argmax(dataset_y, axis=1), np.argmax(prediction_scores, axis=1), prediction_scores)


all_models = [
    ('ResNet50', model_res50_val),
    ('ResNet101', model_res101_val),
    ('EfficientNetB0', model_efnet_val),
    ('VGG16', model_vgg_val),
]

print('All the model Training Data Metrics .......')
evaluate_models(x_train, y_train, all_models)
print('All the model Testing Data Metrics .......')
evaluate_models(x_test, y_test, all_models)
print('All the model Validation Data Metrics .......')
evaluate_models(x_val_res50, y_val_res50, [all_models[0]])
evaluate_models(x_val_res101, y_val_res101, [all_models[1]])
evaluate_models(x_val_efnet, y_val_efnet, [all_models[2]])
evaluate_models(x_val_vgg, y_val_vgg, [all_models[3]])
