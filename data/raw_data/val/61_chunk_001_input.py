import cv2
import optuna
import torch
from ultralytics import YOLO

DATA_CONFIG_PATH = "E:/Projects/shop/data.yaml"
BASE_MODEL = "yolo11m.pt"


def suggest_yolo_hyperparameters(trial):
    return {
        "lr0": trial.suggest_float("lr0", 1e-5, 1e-2, log=True),
        "lrf": trial.suggest_float("lrf", 1e-5, 1e-1, log=True),
        "warmup_epochs": trial.suggest_int("warmup_epochs", 1, 3),
        "mosaic": trial.suggest_float("mosaic", 0.0, 0.5),
        "mixup": trial.suggest_float("mixup", 0.0, 0.4),
        "momentum": trial.suggest_float("momentum", 0.80, 0.97),
    }


def objective(trial):
    model = YOLO(BASE_MODEL)
    params = suggest_yolo_hyperparameters(trial)
    results = model.train(
        data=DATA_CONFIG_PATH,
        optimizer="AdamW",
        epochs=10,
        imgsz=640,
        augment=True,
        batch=16,
        workers=0,
        device=0,
        cache=False,
        amp=True,
        half=True,
        **params,
    )
    score = getattr(results.metrics, "fitness", getattr(results, "fitness", None))
    del model
    torch.cuda.empty_cache()
    return score


study = optuna.create_study(direction="maximize")
study.optimize(objective, n_trials=15)
print(study.best_params)
print(study.best_trial)
