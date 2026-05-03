import optuna
import torch
import lightning.pytorch as pl
from optuna.integration import PyTorchLightningPruningCallback
from optuna.pruners import HyperbandPruner

from BPE_Encoder import token2id, train_dataset, val_dataset
from Transformer import MLLM

torch.set_float32_matmul_precision("high")


def build_trial_model(trial):
    learning_rate = trial.suggest_float("lr", 1e-4, 1e-3, log=True)
    weight_decay = trial.suggest_float("weight_decay", 1e-6, 1e-2, log=True)
    dropout = trial.suggest_float("dropout_percentage", 0.0, 0.15)
    heads = trial.suggest_categorical("heads", [2, 4])
    num_layers = trial.suggest_categorical("num_layers", [2, 3, 4, 6])
    model_dim = trial.suggest_categorical("dim", [48, 64])
    label_smoothing = trial.suggest_float("label_smoothing", 0.0, 0.06)
    pct_start = trial.suggest_float("pct_start", 0.1, 0.5)
    activation = trial.suggest_categorical("activation", ["relu", "gelu"])
    ffn_width = trial.suggest_categorical("ffn_internal", [2, 4])

    return MLLM(
        vocab=len(token2id),
        dim=model_dim,
        pad_idx=token2id["<pad>"],
        max_pos=256,
        QKV_dim=model_dim // heads,
        heads=heads,
        num_layers=num_layers,
        dropout_percentage=dropout,
        learning_rate=learning_rate,
        wd=weight_decay,
        ls=label_smoothing,
        pct_start=pct_start,
        act=activation,
        ffn_internal=ffn_width,
    )


def objective(trial):
    pl.seed_everything(2025 + trial.number, workers=True)
    model = build_trial_model(trial)
    pruning_callback = PyTorchLightningPruningCallback(trial, monitor="Val_Loss")
    early_stopping = pl.callbacks.EarlyStopping(monitor="Val_Loss", patience=5, mode="min")
    trainer = pl.Trainer(
        max_epochs=30,
        accelerator="gpu",
        precision="16-mixed",
        gradient_clip_val=1.0,
        callbacks=[pruning_callback, early_stopping],
        logger=False,
        enable_checkpointing=False,
    )
    trainer.fit(model, train_dataset, val_dataset)
    return trainer.callback_metrics["Val_Loss"].item()


train_stream = torch.load("data/train_texttokens.pt", map_location="cpu").tolist()
val_stream = torch.load("data/val_texttokens.pt", map_location="cpu").tolist()
print(len(train_stream))
print(len(val_stream))
pruner = HyperbandPruner(min_resource=1, max_resource=30, reduction_factor=3)
study = optuna.create_study(direction="minimize", pruner=pruner)
study.optimize(objective, n_trials=25)
print("Best trial:", study.best_trial.params)
