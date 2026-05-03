def train_and_evaluate_model(model_name, epochs=50):
    model = transfer_learning(pretrained_model=model_name, epoch=epochs)
    print(f'{model_name} Test data evaluation .......')
    print()
    model.evaluate(x_test, y_test)
    return model


model_res50 = train_and_evaluate_model('ResNet50')
model_res101 = train_and_evaluate_model('ResNet101')
model_efnet = train_and_evaluate_model('EfficientNetB0')
model_vgg = train_and_evaluate_model('VGG16')
