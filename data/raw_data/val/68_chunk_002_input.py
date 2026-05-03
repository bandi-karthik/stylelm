def build_causal_padding_mask(input_ids, pad_idx):
    batch_size, sequence_length = input_ids.size()
    causal_mask = torch.tril(torch.ones(sequence_length, sequence_length, device=input_ids.device, dtype=torch.bool))
    padding_mask = (input_ids != pad_idx).unsqueeze(1).unsqueeze(2)
    return padding_mask & causal_mask


def apply_decoder_block(hidden_states, layer, mask, num_heads, qkv_dim, dropout):
    batch_size, sequence_length, _ = hidden_states.size()
    normed_states = layer["norm1"](hidden_states)
    query = layer["query"](normed_states).view(batch_size, sequence_length, num_heads, qkv_dim).transpose(1, 2)
    key = layer["key"](normed_states).view(batch_size, sequence_length, num_heads, qkv_dim).transpose(1, 2)
    value = layer["value"](normed_states).view(batch_size, sequence_length, num_heads, qkv_dim).transpose(1, 2)

    attention_scores = torch.matmul(query, key.transpose(-2, -1)) / math.sqrt(qkv_dim)
    attention_scores = attention_scores.masked_fill(~mask, float("-inf"))
    attention_weights = F.softmax(attention_scores, dim=-1)
    attention_context = torch.matmul(attention_weights, value)
    attention_context = dropout(attention_context)
    attention_context = attention_context.transpose(1, 2).contiguous().view(batch_size, sequence_length, num_heads * qkv_dim)

    attention_output = dropout(layer["attention_out"](attention_context))
    residual_state = hidden_states + attention_output
    feed_forward_output = dropout(layer["ffn"](layer["norm2"](residual_state)))
    return residual_state + feed_forward_output


def forward_language_model(model, input_ids):
    batch_size, sequence_length = input_ids.size()
    positions = torch.arange(sequence_length, device=input_ids.device).unsqueeze(0).expand(batch_size, sequence_length)
    hidden_states = model.token_embedding(input_ids) + model.position_embedding(positions)
    mask = build_causal_padding_mask(input_ids, model.pad_idx)
    for layer in model.layers:
        hidden_states = apply_decoder_block(hidden_states, layer, mask, model.num_heads, model.qkv_dim, model.dropout)
    return model.output_head(hidden_states)
