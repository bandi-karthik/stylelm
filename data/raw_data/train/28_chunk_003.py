model_res50 = transfer_learning(pretrained_model='ResNet50',epoch=50)

print('ResNet50 Test data evaluation .......')
print()
model_res50.evaluate(x_test,y_test)

model_res101 = transfer_learning(pretrained_model='ResNet101',epoch=50)

print('ResNet101 Test data evaluation .......')
print()
model_res101.evaluate(x_test,y_test)

model_efnet = transfer_learning(pretrained_model='EfficientNetB0',epoch=50)

print('EfficientNetB0 Test data evaluation .......')
print()
model_efnet.evaluate(x_test,y_test)

model_vgg = transfer_learning(pretrained_model='VGG16',epoch=50)

print('VGG16 Test data evaluation .......')
print()
model_vgg.evaluate(x_test,y_test)
