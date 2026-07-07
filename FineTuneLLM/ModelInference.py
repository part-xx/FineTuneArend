def format_prompt(context, premises, expected_type):
    """Format a prompt in the same way as the training data (jsonl_to_prompt_refactor0)."""
    return str(context) + " " + str(premises) + " " + expected_type


def _apply_chat_template(tokenizer, prompt):
    """Wrap the prompt in the chat template used during training (user/assistant roles)."""
    messages = [{"role": "user", "content": prompt}]
    return tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, tokenize=False
    )


def _strip_think_tags(text):
    """Remove <think>...</think> blocks from model output."""
    import re
    return re.sub(r'<think>.*?</think>\s*', '', text, flags=re.DOTALL).strip()


def call_model(prompt : str, number_of_answers : int = 1, show_probabilities : bool = False, arend_adapters : bool = True, max_tokens : int = 256, model_size : str = "8B"):
    from mlx_lm import load, generate
    import pathFile

    model_map = {
        "8B": ("mlx-community/Qwen3-8B-4bit", pathFile.adapters_Qwen3_8B_path),
        "32B": ("mlx-community/Qwen3-32B-4bit", pathFile.adapters_Qwen3_32B_path),
    }
    if model_size not in model_map:
        raise ValueError(f"Unknown model_size '{model_size}'. Choose from: {list(model_map.keys())}")
    model_name, adapter_path = model_map[model_size]

    if number_of_answers == 1 and arend_adapters:
        import os
        if os.path.exists(adapter_path):
            model, tokenizer = load(
                model_name,
                adapter_path=adapter_path
            )
        else:
            print(f"Warning: adapter path '{adapter_path}' not found, loading base model without adapters.")
            model, tokenizer = load(model_name)
        formatted = _apply_chat_template(tokenizer, prompt)
        return _strip_think_tags(generate(model, tokenizer, prompt=formatted, max_tokens=max_tokens))

    if number_of_answers == 1 and not arend_adapters:
        model, tokenizer = load(model_name)
        formatted = _apply_chat_template(tokenizer, prompt)
        return _strip_think_tags(generate(model, tokenizer, prompt=formatted, max_tokens=max_tokens))
    # Doesn't work for now, as there is no implemented beam_search in mlx_lm TODO: make it work
    return False
    outputs = generate(model,
                       tokenizer,
                       prompt=prompt,
                       max_tokens=100,
                       num_beams=number_of_answers,  # number of sequences to consider
                       num_return_sequences=number_of_answers  # number of sequences to return
    )
    return outputs
