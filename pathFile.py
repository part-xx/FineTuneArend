import os

# Root path of the project
root_path = os.path.dirname(os.path.abspath(__file__))

# Data directory
dataset_path = os.path.join(root_path, "data")

# Specific file paths used in the project
dataset_maker_arend_data = os.path.join(dataset_path, "train.json")
dataset_maker_train = os.path.join(dataset_path, "train.jsonl")
dataset_maker_valid = os.path.join(dataset_path, "valid.jsonl")
dataset_maker_test = os.path.join(dataset_path, "test.jsonl")
dataset_maker_user_prompts = os.path.join(dataset_path, "user_prompts.jsonl")
dataset_maker_user_queries = os.path.join(dataset_path, "user_queries.jsonl")

# Path for saving/loading MLX adapters
adapters_Qwen_1_5_path = os.path.join(root_path, "FineTuneLLM", "adapters")
adapters_Qwen3_8B_path = os.path.join(root_path, "FineTuneLLM", "adapters")
adapters_Qwen3_32B_path = os.path.join(root_path, "FineTuneLLM", "adapters_32B")
