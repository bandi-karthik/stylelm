    annoted = result[0].plot()
    cv2.imshow('AutoCart', annoted)

    if cv2.waitKey(1) & 0xFF == ord('q'):

        break

cap.release()
cv2.destroyAllWindows()


if len(picked)>0:
    for pick,count in picked.items():
        Final_Cart[classes[pick]] = Final_Cart.get(classes[pick],0)+count
        print(f'Picked {count}-{classes[pick]}')

if len(putback)>0:
    print()
    for put,count in putback.items():
        Final_Cart[classes[put]] = Final_Cart.get(classes[put],0)-count
        print(f'Returned {count}-{classes[put]}')
print()
for item,count in pending.items():
    if count>0:
        print(f'CartValue is {count}-{classes[item]}')
    else:
        print('Nothing Bought, Cart is Empty')
