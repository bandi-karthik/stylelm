def language_model_training_step(model, batch):
    input_ids, target_ids = batch
    logits = model(input_ids)
    loss = model.loss_fn(logits.permute(0, 2, 1), target_ids)
    model.log("Train_Loss", loss, prog_bar=True)
    return loss


def language_model_validation_step(model, batch):
    input_ids, target_ids = batch
    logits = model(input_ids)
    loss = model.loss_fn(logits.permute(0, 2, 1), target_ids)
    model.log("Val_Loss", loss, prog_bar=True)
    return loss


def configure_one_cycle_optimizer(model):
    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=model.learning_rate,
        betas=(0.9, 0.99),
        weight_decay=model.weight_decay,
    )
    scheduler = OneCycleLR(
        optimizer,
        max_lr=model.learning_rate,
        total_steps=model.trainer.estimated_stepping_batches,
        pct_start=model.pct_start,
        div_factor=25,
        final_div_factor=10,
    )
    return [optimizer], [{"scheduler": scheduler, "interval": "step", "frequency": 1}]


def log_learning_rate_after_batch(model):
    current_lr = model.trainer.optimizers[0].param_groups[0]["lr"]
    model.log("lr", current_lr, prog_bar=True, logger=False)
