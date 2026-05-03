all_models = [('ResNet50',model_res50_val),('ResNet101',model_res101_val), ('EfficientNetB0',model_efnet_val),('VGG16',model_vgg_val)]

def metrics(x,y,y_scores):
    print()
    cm = confusion_matrix(x,y)
    sns.heatmap(cm,annot=True,fmt='d')
    plt.show()
    print(classification_report(x,y))
    print()
    auc = roc_auc_score(x,y_scores,multi_class='ovr')
    print('Auc Score is =', auc)

def metrics_input(x,y,all_models):
    for model_name, using_model in all_models:
        print()
        print('--------------------------------------')
        print(f'Getting metrics from {model_name}')
        print('--------------------------------------')
        print()
        y_pred = using_model.predict(x)
        metrics(np.argmax(y,axis=1),np.argmax(y_pred,axis=1),y_pred)

print('All the model Training Data Metrics .......')
print()
metrics_input(x_train,y_train,all_models)

print('All the model Testing Data Metrics .......')
print()
metrics_input(x_test,y_test,all_models)

print('All the model Validation Data Metrics .......')
print()
metrics_input(x_val_res50,y_val_res50,[all_models[0]])
metrics_input(x_val_res101,y_val_res101,[all_models[1]])
metrics_input(x_val_efnet,y_val_efnet,[all_models[2]])
metrics_input(x_val_vgg,y_val_vgg,[all_models[3]])
