        self.model_head.weight = self.embedtoken.weight

        self.loss = nn.CrossEntropyLoss(
            ignore_index=pad_idx, label_smoothing=self.ls
        )

    def setup(self, stage=None):
        self.model_head.weight = self.embedtoken.weight

    def forward(self, input):
        tok_embed = self.embedtoken(input)

        B, T = input.size()
        positions = torch.arange(T, device=input.device).unsqueeze(0).expand(B, T)
        pos_embed = self.embedpos(positions)

        causal = torch.tril(torch.ones(T, T, device=input.device, dtype=torch.bool))
        pad_mask = (input != self.pad_idx).unsqueeze(1).unsqueeze(2)
        mask = pad_mask & causal

        contextual_embed = tok_embed + pos_embed

        for layers in self.layers:
            norm_1 = layers["norm1"](contextual_embed)

            Q = layers["Q"](norm_1)
            K = layers["K"](norm_1)
            V = layers["V"](norm_1)

            Q = Q.view(B, T, self.head, self.QKV_dim).transpose(1, 2)
            K = K.view(B, T, self.head, self.QKV_dim).transpose(1, 2)
            V = V.view(B, T, self.head, self.QKV_dim).transpose(1, 2)

            score = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(self.QKV_dim)
            score = score.masked_fill(~mask, float("-inf"))

            final_score = F.softmax(score, dim=-1)
            final_score = torch.matmul(final_score, V)
            final_score = self.dropout(final_score)

            attention = final_score.transpose(1, 2).contiguous().view(B, T, self.head * self.QKV_dim)

            out = layers["headout"](attention)
            out = self.dropout(out)
            x = contextual_embed + out

            norm_2 = layers["norm2"](x)
            ffn = layers["FFN"](norm_2)
            ffn = self.dropout(ffn)

            x = x + ffn
            contextual_embed = x
