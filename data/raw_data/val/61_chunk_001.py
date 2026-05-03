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
