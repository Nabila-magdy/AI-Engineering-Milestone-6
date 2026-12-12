
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig, get_peft_model

MODEL_NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"

print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Loading model...")

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    low_cpu_mem_usage=True
)

model.config.use_cache = False

config = LoraConfig(
    r=4,
    lora_alpha=8,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)

model = get_peft_model(model, config)
model.train()

text = (
    "### Instruction:\n"
    "What is RAM?\n"
    "### Response:\n"
    "RAM is temporary memory used by a computer "
    "to store data and programs currently in use."
)

inputs = tokenizer(
    text,
    return_tensors="pt",
    truncation=True,
    max_length=64
)

print("Starting one training step...")

outputs = model(**inputs, labels=inputs["input_ids"])
loss = outputs.loss

loss.backward()

print("Training step completed!")
print("Loss:", loss.item())

print("LoRA parameters:")
model.print_trainable_parameters()

del model, tokenizer, inputs, outputs, loss