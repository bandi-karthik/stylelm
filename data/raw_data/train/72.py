import torch 
import torch.nn as nn
import torch.nn.functional as F
import lightning.pytorch as pl
import optuna
from optuna.pruners import HyperbandPruner
from optuna.integration import PyTorchLightningPruningCallback
torch.set_float32_matmul_precision('high')

from BPE_Encoder import token2id, train_dataset, val_dataset
from Transformer import MLLM

# Train tokens
train_ids = torch.load("data\train_texttokens.pt", map_location="cpu")
train_ids_stream       = train_ids.tolist() 
print(len(train_ids_stream))

# validation set tokens 
val_ids = torch.load("data\val_texttokens.pt", map_location="cpu")
val_ids_stream       = val_ids.tolist()
print(len(val_ids_stream))

def objective(trial):


    seed = 2025 + trial.number
    pl.seed_everything(seed, workers=True)


    lr   = trial.suggest_float("lr", 1e-4, 1e-3, log=True)
    wd   = trial.suggest_float("weight_decay", 1e-6, 1e-2, log=True)
    dropout_percentage = trial.suggest_float("dropout_percentage", 0, 0.15)

    heads      = trial.suggest_categorical("heads", [2,4])
    num_layers = trial.suggest_categorical("num_layers", [2,3,4,6])
    dim        = trial.suggest_categorical("dim", [48,64])

    ls         = trial.suggest_float("label_smoothing", 0, 0.06)
    pct_start = trial.suggest_float("pct_start", 0.1, 0.5)
    act = trial.suggest_categorical("activation", ["relu", "gelu"])
    ffn_internal = trial.suggest_categorical('ffn_internal', [2,4])


    model = MLLM(vocab=len(token2id), dim=dim, pad_idx=token2id['<pad>'], max_pos=256, QKV_dim=dim // heads, heads=heads, num_layers=num_layers, 
                 dropout_percentage=dropout_percentage, learning_rate=lr, wd=wd, ls=ls, pct_start = pct_start, act=act, ffn_internal = ffn_internal)

    callback_prune = PyTorchLightningPruningCallback(trial, monitor="Val_Loss")

    early_call= pl.callbacks.EarlyStopping( monitor="Val_Loss", patience=5, mode="min")


    trainer = pl.Trainer(
        max_epochs=30,
        accelerator="gpu",
        precision="16-mixed",
        gradient_clip_val=1.0,        
        callbacks=[callback_prune,early_call],
        logger=False,
        enable_checkpointing=False,
    )

    trainer.fit(model, train_dataset, val_dataset)

    val_loss = trainer.callback_metrics["Val_Loss"].item()


    return val_loss



pruner = HyperbandPruner(min_resource=1, max_resource=30, reduction_factor=3)

study = optuna.create_study(direction="minimize", pruner=pruner)
study.optimize(objective, n_trials=25) 

print("Best trial:", study.best_trial.params)
