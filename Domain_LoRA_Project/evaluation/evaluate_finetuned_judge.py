
import json
import requests
import os

INPUT_FILE = "results/finetuned_evaluation.json"
OUTPUT_FILE = "results/finetuned_evaluation_with_judge.json"

URL = "http://localhost:11434/api/generate"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

final_passed = 0
final_failed = 0
total_score = 0

for item in data["results"]:
    prompt = f"""
You are an AI evaluator.

Question: {item["question"]}
Expected Answer: {item["expected"]}
Model Answer: {item["answer"]}

Give a score from 1 to 5.

5 = Completely correct and includes all important information.
4 = Correct but missing a small detail.
3 = Partially correct but missing important information.
2 = Mostly incorrect or contains major mistakes.
1 = Completely incorrect or unrelated.

Important rules:
- Compare the meaning, not exact words.
- Missing important information must reduce the score.
- If an answer misses an essential defining property, its score must not exceed 3.
- If the answer gives a completely false definition, assign score 1.

Return JSON with: score and reason.
"""

    response = requests.post(
        URL,
        json={
            "model": "qwen2.5:1.5b",
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {"temperature": 0}
        },
        timeout=300
    )

    evaluation = json.loads(response.json()["response"])
    score = int(evaluation["score"])

    if score < 1 or score > 5:
        raise ValueError("Invalid judge score")

    item["judge_score"] = score
    item["judge_reason"] = evaluation["reason"]

    if score >= 4:
        item["final_result"] = "PASS"
        final_passed += 1
    else:
        item["final_result"] = "FAIL"
        final_failed += 1

    total_score += score

    print(
        item["question"],
        "| Score:", score,
        "| Final:", item["final_result"]
    )

total = len(data["results"])

data["judge_passed"] = final_passed
data["judge_failed"] = final_failed
data["final_pass_rate"] = round(final_passed / total * 100, 2)
data["average_judge_score"] = round(total_score / total, 2)

os.makedirs("results", exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("\nFine-tuned Evaluation with Judge Completed!")
print("Final Passed:", final_passed)
print("Final Failed:", final_failed)
print("Final Pass Rate:", data["final_pass_rate"], "%")
print("Average Judge Score:", data["average_judge_score"], "/ 5")
print("Saved to:", OUTPUT_FILE)
