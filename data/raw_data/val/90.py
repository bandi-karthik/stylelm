from ultralytics import YOLO
import cv2
import optuna
import torch

def objective(trial):
    model = YOLO("yolo11m.pt")

    lr = trial.suggest_float('lr0',1e-5, 1e-2, log=True) 
    step = trial.suggest_float('lrf',1e-5, 1e-1, log=True)
    warmpup = trial.suggest_int('warmup_epochs',1,3)
    mos = trial.suggest_float('mosaic',0,0.5)
    mix = trial.suggest_float('mixup',0,0.4)
    momentum = trial.suggest_float('momentum', 0.80, 0.97)


    results = model.train(data='E:/Projects/shop/data.yaml',optimizer='AdamW', lr0=lr, lrf=step, warmup_epochs = warmpup, epochs= 10,imgsz = 640, augment=True, batch=16, 
                mosaic = mos, mixup = mix, workers=0,device=0,       
                cache=False, amp=True, half=True, momentum=momentum )
    
    #f1_mean = results.metrics.box.f1.mean().item()

    try:
        value = results.metrics.fitness
    except:
        value = results.fitness

    del model
    torch.cuda.empty_cache()
    
    return value

study = optuna.create_study(direction="maximize")
study.optimize(objective, n_trials=15)

print(study.best_params)
print()
print(study.best_trial)

model = YOLO("yolo11m.pt")
model.train(data='E:/Projects/shop/data.yaml',optimizer='AdamW',epochs= 50,imgsz = 640, augment=True, batch=16,workers=4,device=0,amp=True,
            lr0 = 0.0005156090811952381, lrf = 0.0002484430690438915, warmup_epochs = 3, mosaic = 0.20072418771929923, mixup = 0.2744965155223938, momentum = 0.8206462601633049)

detect = YOLO("E:/Projects/shop/runs/detect/train16/weights/best.pt")
cap = cv2.VideoCapture(0)

#detect.val()

cv2.namedWindow('Live', cv2.WINDOW_NORMAL)

while True:

    a, frames = cap.read()

    if not a:
        break

    result = detect.predict(source=frames, show=False, conf=0.4,  max_det=300, nms=False, agnostic_nms=False)
                            # conf=0.28,source=frames, nms=False) # conf=0.25, iou=0.3, max_det=300)
    annoted = result[0].plot()

    cv2.imshow('Live', annoted)

    if cv2.waitKey(1) & cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
