
import json
import torch
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    Trainer,
    TrainingArguments,
    DataCollatorForLanguageModeling
)
from peft import LoraConfig, get_peft_model

MODEL_NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"

DATA_FILE = "dataset/filtered_dataset.json"
OUTPUT_DIR = "adapters/smollm2-computer-science"

print("Loading dataset...")

with open(DATA_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

data = data[:20]

print("Training examples:", len(data))

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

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
model.print_trainable_parameters()

print("Preparing examples...")

class ComputerDataset(torch.utils.data.Dataset):
    def __init__(self, examples):
        self.examples = []

        for item in examples:
            text = (
                "### Instruction:\n"
                + item["instruction"]
                + "\n### Response:\n"
                + item["response"]
            )

            tokens = tokenizer(
                text,
                truncation=True,
                max_length=96,
                padding="max_length",
                return_tensors="pt"
            )

            self.examples.append({
                "input_ids": tokens["input_ids"][0],
                "attention_mask": tokens["attention_mask"][0]
            })

    def __len__(self):
        return len(self.examples)

    def __getitem__(self, index):
        return self.examples[index]

train_dataset = ComputerDataset(data)

args = TrainingArguments(
    output_dir="results/training_test",
    per_device_train_batch_size=1,
    gradient_accumulation_steps=1,
    num_train_epochs=1,
    learning_rate=0.0001,
    logging_steps=1,
    save_strategy="no",
    report_to="none",
    dataloader_num_workers=0,
    use_cpu=True
)

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=train_dataset,
    data_collator=DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    )
)

print("Starting LoRA training...")

trainer.train()

print("Saving LoRA adapter...")

model.save_pretrained(OUTPUT_DIR)
tokenizer.save_pretrained(OUTPUT_DIR)

print("Training completed!")
print("Adapter saved in:", OUTPUT_DIR)