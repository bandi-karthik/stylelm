        x = self.model_head(x)
        return x

    def training_step(self, batch, batch_idx):
        x_train, y_train = batch
        preds = self(x_train)
        loss = self.loss(preds.permute(0, 2, 1), y_train)
        self.log("Train_Loss", loss, prog_bar=True)
        return loss

    def validation_step(self, batch, batch_idx):
        x_val, y_val = batch
        preds = self(x_val)
        loss = self.loss(preds.permute(0, 2, 1), y_val)
        self.log("Val_Loss", loss, prog_bar=True)
        return loss

    def configure_optimizers(self):
        optimizer = torch.optim.AdamW(
            self.parameters(),
            lr=self.learning_rate,
            betas=(0.9, 0.99),
            weight_decay=self.wd,
        )

        total_steps = self.trainer.estimated_stepping_batches
        scheduler = {
            'scheduler': OneCycleLR(
                optimizer,
                max_lr=self.learning_rate,
                total_steps=total_steps,
                pct_start=self.pct_start,
                div_factor=25,
                final_div_factor=10
            ),
            'interval': 'step',
            'frequency': 1,
        }
        return [optimizer], [scheduler]
    
    
    def on_train_batch_end(self, *_):
        lr = self.trainer.optimizers[0].param_groups[0]['lr']
        self.log("lr", lr, prog_bar=True, logger=False)
