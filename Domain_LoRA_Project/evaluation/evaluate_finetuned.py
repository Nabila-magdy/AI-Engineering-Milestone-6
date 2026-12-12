
import json
import os
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

MODEL_NAME = "HuggingFaceTB/SmolLM2-135M-Instruct"

ADAPTER_PATH = "adapters/smollm2-computer-science"

test_cases = [
    ("What is Python?", "programming language"),
    ("What is RAM?", "Random Access Memory"),
    ("What is CPU?", "Central Processing Unit"),
    ("What is an Operating System?", "manages computer hardware"),
    ("What is a Database?", "structured collection of data"),
    ("What is Software?", "programs and applications"),
    ("What is Hardware?", "physical components"),
    ("What is ROM?", "Read Only Memory"),
    ("What is SSD?", "Solid State Drive"),
    ("What is HDD?", "Hard Disk Drive"),
    ("What is GPU?", "Graphics Processing Unit"),
    ("What is an Input Device?", "input device"),
    ("What is an Output Device?", "output device"),
    ("What is a Keyboard?", "input device"),
    ("What is a Mouse?", "pointing device"),
    ("What is a Monitor?", "output device"),
    ("What is a Printer?", "output device"),
    ("What is a Computer Network?", "connected computers"),
    ("What is the Internet?", "global network"),
    ("What is an IP Address?", "Internet Protocol"),
    ("What is a URL?", "Uniform Resource Locator"),
    ("What is a Web Browser?", "web pages"),
    ("What is a Compiler?", "translates"),
    ("What is an Algorithm?", "step-by-step"),
    ("What is a Variable in Programming?", "stores data"),
    ("What is a Function in Programming?", "reusable"),
    ("What is a Loop in Programming?", "repeat"),
    ("What is an Array?", "collection"),
    ("What is a Computer File?", "data"),
    ("What is a Folder?", "files")
]


def main():
    torch.set_num_threads(2)

    print("Loading tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    print("Loading base model...")
    base_model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        low_cpu_mem_usage=True
    )

    print("Loading trained LoRA adapter...")
    model = PeftModel.from_pretrained(
        base_model,
        ADAPTER_PATH
    )

    model.eval()

    results = []
    passed = 0

    print("\nStarting Fine-tuned Model Evaluation...\n")

    for i, (question, expected) in enumerate(test_cases, 1):

        prompt = (
            f"### Instruction:\n{question}\n"
            f"### Response:\n"
        )

        inputs = tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=96
        )

        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=80,
                do_sample=False,
                pad_token_id=tokenizer.eos_token_id
            )

        answer = tokenizer.decode(
            outputs[0][inputs["input_ids"].shape[1]:],
            skip_special_tokens=True
        ).strip()

        is_pass = expected.lower() in answer.lower()

        if is_pass:
            passed += 1

        results.append({
            "question": question,
            "expected": expected,
            "answer": answer,
            "pass": is_pass
        })

        print(f"{i}/30 - {'PASS' if is_pass else 'FAIL'}")
        print("Question:", question)
        print("Answer:", answer)
        print("-" * 40)

    os.makedirs("results", exist_ok=True)

    report = {
        "model": MODEL_NAME,
        "adapter": ADAPTER_PATH,
        "evaluation_type": "Fine-tuned Model",
        "total": len(test_cases),
        "passed": passed,
        "failed": len(test_cases) - passed,
        "pass_rate": round(
            passed / len(test_cases) * 100, 2
        ),
        "results": results
    }

    with open(
        "results/finetuned_evaluation.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    print("\nFine-tuned Evaluation Completed!")
    print("Passed:", passed)
    print("Failed:", len(test_cases) - passed)
    print("Pass Rate:", report["pass_rate"], "%")
    print("Saved to results/finetuned_evaluation.json")


if __name__ == "__main__":
    main()