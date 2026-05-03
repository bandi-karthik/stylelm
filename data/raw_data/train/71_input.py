from collections import Counter

import lightning.pytorch as pl
import torch
from lightning.pytorch.callbacks import EarlyStopping, ModelCheckpoint

from BPE_Encoder import token2id, train_dataset, val_dataset
from Transformer import MLLM


torch.set_float32_matmul_precision("high")


def load_token_stream(path):
    token_tensor = torch.load(path, map_location="cpu")
    token_stream = token_tensor.tolist()
    print(len(token_stream))
    return token_stream


def calculate_ngram_overlap(train_ids, val_ids, n):
    train_ngrams = Counter(
        tuple(train_ids[index:index + n])
        for index in range(len(train_ids) - n + 1)
    )
    val_ngrams = Counter(
        tuple(val_ids[index:index + n])
        for index in range(len(val_ids) - n + 1)
    )

    overlap_count = sum((train_ngrams & val_ngrams).values())
    validation_count = sum(val_ngrams.values())
    return overlap_count / validation_count if validation_count else 0.0


def build_model(params):
    return MLLM(
        vocab=len(token2id),
        dim=params["dim"],
        pad_idx=token2id["<pad>"],
        max_pos=512,
        QKV_dim=params["dim"] // params["heads"],
        heads=params["heads"],
        num_layers=params["num_layers"],
        dropout_percentage=params["dropout_percentage"],
        learning_rate=params["lr"],
        wd=params["weight_decay"],
        ls=params["label_smoothing"],
        pct_start=params["pct_start"],
        act=params["activation"],
        ffn_internal=params["ffn_internal"],
    )


def build_trainer():
    early_stop = EarlyStopping(
        monitor="Val_Loss",
        patience=5,
        verbose=True,
        mode="min",
    )
    checkpoint = ModelCheckpoint(
        monitor="Val_Loss",
        mode="min",
        save_top_k=1,
        filename="best",
    )

    return pl.Trainer(
        max_epochs=100,
        accelerator="gpu",
        precision="16-mixed",
        gradient_clip_val=1.0,
        callbacks=[checkpoint, early_stop],
    )


if __name__ == "__main__":
    train_ids_stream = load_token_stream("data\\train_texttokens.pt")
    val_ids_stream = load_token_stream("data\\val_texttokens.pt")

    for ngram_size in (5, 10, 15):
        overlap_rate = calculate_ngram_overlap(train_ids_stream, val_ids_stream, ngram_size)
        print(f"{ngram_size}-gram overlap: {overlap_rate:.4%}")

    best_parameters = {
        "lr": 0.0008846917512346465,
        "weight_decay": 0.00029475907910799643,
        "dropout_percentage": 0.0010306170289606452,
        "heads": 4,
        "num_layers": 6,
        "dim": 64,
        "label_smoothing": 0.019019051540349757,
        "pct_start": 0.35980068988151803,
        "activation": "gelu",
        "ffn_internal": 4,
    }

    model = build_model(best_parameters)
    trainer = build_trainer()
    trainer.fit(model, train_dataset, val_dataset)
