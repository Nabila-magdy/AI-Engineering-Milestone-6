# Domain LoRA Adapter & Evaluation Ablation
## 1. Project Overview
This project implements domain-specific fine-tuning using **Low-Rank Adaptation (LoRA)** on the `SmolLM2-135M-Instruct` language model.
The objective is to adapt a small pre-trained language model to the **Computer Fundamentals** domain and evaluate its performance before and after fine-tuning.
The project also explores two evaluation approaches:
- Exact Match Evaluation.
- LLM-as-a-Judge Evaluation.

The base and fine-tuned models are evaluated using the same 30 test questions to provide a consistent comparison.

## 2. Objectives

- Prepare and filter a domain-specific dataset.
- Fine-tune a pre-trained language model using LoRA.
- Save the trained adapter separately from the base model.
- Evaluate the base model and fine-tuned model.
- Compare exact matching and semantic evaluation results.
- Analyze the limitations of automated evaluation.

## 3. Base Model

The project uses:

**HuggingFaceTB/SmolLM2-135M-Instruct**

This is a small instruction-tuned language model used as the starting point for domain adaptation.

## 4. Project Architecture

The project follows these main stages:

1. Dataset preparation.
2. Dataset filtering.
3. LoRA fine-tuning.
4. Base model evaluation.
5. Fine-tuned model evaluation.
6. LLM-as-a-Judge evaluation.
7. Results comparison.

## 5. Dataset

The dataset focuses on basic computer fundamentals concepts, including:

- Computer Hardware and Software.
- CPU and RAM.
- ROM.
- Operating Systems.
- Databases.
- Input and Output Devices.
- Computer Networks.

The dataset is prepared and filtered before training.

The final filtered dataset is stored in:

`dataset/filtered_dataset.json`

The training script uses the first 20 examples from the filtered dataset.

## 6. LoRA Fine-Tuning

The project uses **LoRA (Low-Rank Adaptation)**, a parameter-efficient fine-tuning technique.

Instead of updating all parameters of the original model, LoRA introduces small trainable adapter weights.

### Training Configuration

| Parameter | Value |
|---|---|
| Base Model | SmolLM2-135M-Instruct |
| LoRA Rank | 4 |
| LoRA Alpha | 8 |
| LoRA Dropout | 0.05 |
| Target Modules | q_proj, v_proj |
| Epochs | 1 |
| Batch Size | 1 |
| Learning Rate | 0.0001 |
| Training Device | CPU |

### Adapter Output

The trained adapter is saved in:

`adapters/smollm2-computer-science`

The adapter can be loaded together with the original base model for inference.

## 7. Evaluation Methodology

Both models were evaluated using the same 30 test questions.

### 7.1 Exact Match Evaluation

This method checks whether the generated answer contains the expected answer phrase.

It provides a simple way to measure exact matching between the generated output and the expected answer.

### 7.2 LLM-as-a-Judge Evaluation

A separate language model, `qwen2.5:1.5b`, is used as an evaluator.

It assigns a score from 1 to 5 based on the semantic correctness of the generated answer.

The evaluation criteria are:

- 5: Correct with all important information.
- 4: Correct with minor details missing.
- 3: Partially correct.
- 2: Mostly incorrect.
- 1: Completely incorrect or unrelated.

A score of 4 or higher is considered a passing result.

## 8. Experimental Results

### 8.1 Exact Match Results

| Metric | Base Model | Fine-tuned Model |
|---|---:|---:|
| Total Questions | 30 | 30 |
| Passed | 20 | 20 |
| Failed | 10 | 10 |
| Pass Rate | 66.67% | 66.67% |

### 8.2 LLM-as-a-Judge Results

| Metric | Base Model | Fine-tuned Model |
|---|---:|---:|
| Total Questions | 30 | 30 |
| Judge Passed | 29 | 30 |
| Judge Failed | 1 | 0 |
| Final Pass Rate | 96.67% | 100% |
| Average Judge Score | 4.87/5 | 5.00/5 |

### 8.3 Results Analysis

The Exact Match evaluation shows that both models achieved the same pass rate of 66.67%.

The LLM-as-a-Judge evaluation reported a slightly higher score for the fine-tuned model.

However, the judge sometimes assigned high scores to answers containing inaccurate or mixed information.

Therefore, the judge results should be interpreted cautiously. The observed scores do not independently establish that fine-tuning improved the model's actual answer quality.

## 9. Project Structure

```text
Domain_LoRA_Project/
│
├── adapters/
│   └── smollm2-computer-science/
│       ├── adapter_config.json
│       ├── adapter_model.safetensors
│       ├── chat_template.jinja
│       └── README.md
│
├── dataset/
│   ├── computer_fundamentals_pilot.json
│   ├── computer_fundamentals.json
│   ├── train.json
│   ├── validation.json
│   ├── filtered_dataset.json
│   └── filter_report.csv
│
├── evaluation/
│   ├── evaluate_base.py
│   ├── evaluate_base.judge.py
│   ├── evaluate_finetuned.py
│   └── evaluate_finetuned_judge.py
│
├── results/
│   ├── base_evaluation.json
│   ├── base_evaluation_with_judge.json
│   ├── finetuned_evaluation.json
│   └── finetuned_evaluation_with_judge.json
│
├── training/
│   ├── filter_dataset.py
│   ├── prepare_dataset.py
│   ├── test_training.py
│   └── training_lora.py
│
├── README.md
└── project_structure.txt
```

## 10. Technologies Used

- Python 3.11.9
- PyTorch
- Hugging Face Transformers
- Hugging Face PEFT
- LoRA
- Qwen2.5-1.5B (LLM Judge)

## 11. Limitations

- The training dataset is relatively small.
- Only 20 training examples were used.
- Training was performed for one epoch.
- The Exact Match metric does not fully capture semantic correctness.
- The LLM Judge may produce overly optimistic scores.
- Further experiments and human evaluation are needed to establish reliable improvements.

## 12. Conclusion

This project demonstrates how LoRA can be used to fine-tune a small language model for a specific knowledge domain.

It also demonstrates the importance of using multiple evaluation methods when assessing language models.

The experimental results highlight that exact matching and semantic judging can produce different assessments, and that automated evaluation should be interpreted carefully.

## 13. Author

AI Engineering Project – Milestone 6
