import torch 
import lightning.pytorch as pl
from lightning.pytorch.callbacks import EarlyStopping, ModelCheckpoint
from collections import Counter
torch.set_float32_matmul_precision('high')

from BPE_Encoder import  token2id, train_dataset, val_dataset
from Transformer import MLLM

# Train tokens
train_ids = torch.load("data\train_texttokens.pt", map_location="cpu")
train_ids_stream       = train_ids.tolist()
print(len(train_ids_stream))


# validation set tokens 
val_ids = torch.load("data\val_texttokens.pt", map_location="cpu")
val_ids_stream       = val_ids.tolist()
print(len(val_ids_stream))

def overlap_memorize(train_ids, val_ids, n=10):

    train_ngrams = Counter(
        tuple(train_ids[i : i + n]) 
        for i in range(len(train_ids) - n + 1)
    )
    val_ngrams = Counter(
        tuple(val_ids[i : i + n]) 
        for i in range(len(val_ids) - n + 1)
    )

    overlap = sum((train_ngrams & val_ngrams).values())
    total_val = sum(val_ngrams.values())
    return overlap / total_val

for n in (5, 10, 15):
    rate = overlap_memorize(train_ids_stream, val_ids_stream, n)
    print(f"{n}-gram overlap: {rate:.4%}")

best_parameters = {'lr': 0.0008846917512346465, 'weight_decay': 0.00029475907910799643, 'dropout_percentage': 0.0010306170289606452, 'heads': 4, 'num_layers': 6, 'dim': 64, 
 'label_smoothing': 0.019019051540349757, 'pct_start': 0.35980068988151803, 'activation': 'gelu', 'ffn_internal': 4}

model = MLLM(
    vocab=len(token2id),
    dim=best_parameters["dim"],
    pad_idx=token2id["<pad>"],
    max_pos=512,
    QKV_dim=best_parameters["dim"] // best_parameters["heads"],
    heads=best_parameters["heads"],
    num_layers=best_parameters["num_layers"],
    dropout_percentage=best_parameters["dropout_percentage"],
    learning_rate=best_parameters["lr"],
    wd=best_parameters["weight_decay"],
    ls=best_parameters["label_smoothing"],pct_start = best_parameters['pct_start'], act=best_parameters['activation'], ffn_internal = best_parameters['ffn_internal'])


early_stop = EarlyStopping(monitor="Val_Loss", patience=5, verbose=True, mode="min")
checkpoint = ModelCheckpoint(
    monitor="Val_Loss",
    mode="min",
    save_top_k=1,
    filename="best")

trainer = pl.Trainer(
        max_epochs=100,
        accelerator="gpu",
        precision="16-mixed",
        gradient_clip_val=1.0,        
        callbacks=[checkpoint,early_stop])

trainer.fit(model, train_dataset, val_dataset)
