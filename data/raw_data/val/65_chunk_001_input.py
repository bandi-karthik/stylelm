from collections import Counter

import torch
import lightning.pytorch as pl
from lightning.pytorch.callbacks import EarlyStopping, ModelCheckpoint

from BPE_Encoder import token2id, train_dataset, val_dataset
from Transformer import MLLM

torch.set_float32_matmul_precision("high")


def load_token_stream(path):
    return torch.load(path, map_location="cpu").tolist()


def calculate_ngram_overlap(train_ids, val_ids, ngram_size=10):
    train_ngrams = Counter(tuple(train_ids[index:index + ngram_size]) for index in range(len(train_ids) - ngram_size + 1))
    val_ngrams = Counter(tuple(val_ids[index:index + ngram_size]) for index in range(len(val_ids) - ngram_size + 1))
    overlap_count = sum((train_ngrams & val_ngrams).values())
    validation_count = sum(val_ngrams.values())
    return overlap_count / validation_count if validation_count else 0.0


def build_model(parameters):
    return MLLM(
        vocab=len(token2id),
        dim=parameters["dim"],
        pad_idx=token2id["<pad>"],
        max_pos=512,
        QKV_dim=parameters["dim"] // parameters["heads"],
        heads=parameters["heads"],
        num_layers=parameters["num_layers"],
        dropout_percentage=parameters["dropout_percentage"],
        learning_rate=parameters["lr"],
        wd=parameters["weight_decay"],
        ls=parameters["label_smoothing"],
        pct_start=parameters["pct_start"],
        act=parameters["activation"],
        ffn_internal=parameters["ffn_internal"],
    )


train_stream = load_token_stream("data/train_texttokens.pt")
val_stream = load_token_stream("data/val_texttokens.pt")
for size in (5, 10, 15):
    print(f"{size}-gram overlap: {calculate_ngram_overlap(train_stream, val_stream, size):.4%}")

best_parameters = {"lr": 0.0008846917512346465, "weight_decay": 0.00029475907910799643, "dropout_percentage": 0.0010306170289606452, "heads": 4, "num_layers": 6, "dim": 64, "label_smoothing": 0.019019051540349757, "pct_start": 0.35980068988151803, "activation": "gelu", "ffn_internal": 4}
model = build_model(best_parameters)
callbacks = [
    EarlyStopping(monitor="Val_Loss", patience=5, verbose=True, mode="min"),
    ModelCheckpoint(monitor="Val_Loss", mode="min", save_top_k=1, filename="best"),
]
trainer = pl.Trainer(max_epochs=100, accelerator="gpu", precision="16-mixed", gradient_clip_val=1.0, callbacks=callbacks)
trainer.fit(model, train_dataset, val_dataset)
