import lightning.pytorch as pl
import optuna
import torch
from optuna.integration import PyTorchLightningPruningCallback
from optuna.pruners import HyperbandPruner

from BPE_Encoder import token2id, train_dataset, val_dataset
from Transformer import MLLM


torch.set_float32_matmul_precision("high")


def load_token_count(path):
    token_tensor = torch.load(path, map_location="cpu")
    token_stream = token_tensor.tolist()
    print(len(token_stream))
    return token_stream


def create_model_from_trial(trial):
    learning_rate = trial.suggest_float("lr", 1e-4, 1e-3, log=True)
    weight_decay = trial.suggest_float("weight_decay", 1e-6, 1e-2, log=True)
    dropout = trial.suggest_float("dropout_percentage", 0.0, 0.15)

    heads = trial.suggest_categorical("heads", [2, 4])
    num_layers = trial.suggest_categorical("num_layers", [2, 3, 4, 6])
    dim = trial.suggest_categorical("dim", [48, 64])

    label_smoothing = trial.suggest_float("label_smoothing", 0.0, 0.06)
    pct_start = trial.suggest_float("pct_start", 0.1, 0.5)
    activation = trial.suggest_categorical("activation", ["relu", "gelu"])
    ffn_internal = trial.suggest_categorical("ffn_internal", [2, 4])

    return MLLM(
        vocab=len(token2id),
        dim=dim,
        pad_idx=token2id["<pad>"],
        max_pos=256,
        QKV_dim=dim // heads,
        heads=heads,
        num_layers=num_layers,
        dropout_percentage=dropout,
        learning_rate=learning_rate,
        wd=weight_decay,
        ls=label_smoothing,
        pct_start=pct_start,
        act=activation,
        ffn_internal=ffn_internal,
    )


def objective(trial):
    seed = 2025 + trial.number
    pl.seed_everything(seed, workers=True)

    model = create_model_from_trial(trial)

    pruning_callback = PyTorchLightningPruningCallback(trial, monitor="Val_Loss")
    early_stop = pl.callbacks.EarlyStopping(
        monitor="Val_Loss",
        patience=5,
        mode="min",
    )

    trainer = pl.Trainer(
        max_epochs=30,
        accelerator="gpu",
        precision="16-mixed",
        gradient_clip_val=1.0,
        callbacks=[pruning_callback, early_stop],
        logger=False,
        enable_checkpointing=False,
    )

    trainer.fit(model, train_dataset, val_dataset)
    return trainer.callback_metrics["Val_Loss"].item()


if __name__ == "__main__":
    load_token_count("data\\train_texttokens.pt")
    load_token_count("data\\val_texttokens.pt")

    pruner = HyperbandPruner(min_resource=1, max_resource=30, reduction_factor=3)
    study = optuna.create_study(direction="minimize", pruner=pruner)
    study.optimize(objective, n_trials=25)

    print("Best trial:", study.best_trial.params)
