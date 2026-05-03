def train_with_validation_and_report(model_name):
    model, history, x_val, y_val = transfer_learning(pretrained_model=model_name, epoch=100, validation=True)
    train_error = [1 - value for value in history.history['accuracy']]
    validation_error = [1 - value for value in history.history['val_accuracy']]
    epochs = range(1, len(train_error) + 1)

    plt.plot(epochs, train_error, label='Train Error')
    plt.plot(epochs, validation_error, label='Validation Error')
    plt.title(f'{model_name} early stopage plot')
    plt.xlabel('Epochs')
    plt.ylabel('Error')
    plt.legend()
    plt.show()

    print('Validation errors are ...............')
    print(validation_error)
    print('Training errors are .................')
    print(train_error)
    print('The Best Epoch is at ', epochs[np.argmin(validation_error)])
    print(f'{model_name} Test data evaluation on earlystopage model .......')
    print()
    model.evaluate(x_test, y_test)
    return model, history, x_val, y_val


model_efnet_val, values_efnet, x_val_efnet, y_val_efnet = train_with_validation_and_report('EfficientNetB0')
model_vgg_val, values_vgg, x_val_vgg, y_val_vgg = train_with_validation_and_report('VGG16')
