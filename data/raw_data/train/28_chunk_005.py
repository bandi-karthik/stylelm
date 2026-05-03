model_efnet_val,values_efnet,x_val_efnet,y_val_efnet = transfer_learning(pretrained_model='EfficientNetB0',epoch=100,validation=True)

train_error = [1-i for i in values_efnet.history['accuracy']]
val_error = [1-i for i in values_efnet.history['val_accuracy']]
num_epochs = range(1,len(train_error)+1)
plt.plot(num_epochs,train_error,label='Train Error')
plt.plot(num_epochs,val_error,label='Validation Error')
plt.title('EfficientNetB0 early stopage plot')
plt.xlabel('Epochs')
plt.ylabel('Error')
plt.legend()
plt.show()

print('Validation errors are ...............')
print()
print(val_error)
print()
print('Training errors are .................')
print(train_error)
print()
print('The Best Epoch is at ', num_epochs[np.argmin(val_error)])

print('EfficientNetB0 Test data evaluation on earlystopage model .......')
print()
model_efnet_val.evaluate(x_test,y_test)

model_vgg_val,values_vgg,x_val_vgg,y_val_vgg = transfer_learning(pretrained_model='VGG16',epoch=100,validation=True)

train_error = [1-i for i in values_vgg.history['accuracy']]
val_error = [1-i for i in values_vgg.history['val_accuracy']]
num_epochs = range(1,len(train_error)+1)
plt.plot(num_epochs,train_error,label='Train Error')
plt.plot(num_epochs,val_error,label='Validation Error')
plt.title('VGG16 early stopage plot')
plt.xlabel('Epochs')
plt.ylabel('Error')
plt.legend()
plt.show()

print('Validation errors are ...............')
print()
print(val_error)
print()
print('Training errors are .................')
print(train_error)
print()
print('The Best Epoch is at ', num_epochs[np.argmin(val_error)])

print('VGG16 Test data evaluation on earlystopage model .......')
print()
model_vgg_val.evaluate(x_test,y_test)
