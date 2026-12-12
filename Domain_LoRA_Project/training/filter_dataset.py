
import csv
import json
import os

SOURCE_FILE = "dataset/source_dataset.csv"
OUTPUT_FILE = "dataset/filtered_dataset.json"
REPORT_FILE = "dataset/filter_report.txt"

keywords = [
    "computer", "python", "programming", "java", "algorithm",
    "data structure", "stack", "queue", "tree", "graph",
    "sorting", "searching", "recursion", "big o",
    "operating system", "process", "thread", "memory",
    "kernel", "deadlock", "paging",
    "database", "dbms", "sql", "query", "transaction",
    "index", "normalization",
    "network", "tcp", "udp", "ip address", "dns",
    "router", "http", "firewall",
    "cybersecurity", "encryption", "authentication",
    "software", "variable", "function", "class",
    "object oriented", "loop", "exception",
    "binary", "file system", "compiler"
]

accepted = []
seen = set()

with open(SOURCE_FILE, "r", encoding="utf-8-sig") as file:
    rows = csv.DictReader(file)

    for row in rows:
        question = row["instruction"].strip()
        answer = row["response"].strip()

        if not question or not answer:
            continue

        text = question.lower()

        if not any(word in text for word in keywords):
            continue

        key = (question.lower(), answer.lower())

        if key in seen:
            continue

        seen.add(key)

        accepted.append({
            "instruction": question,
            "response": answer
        })

os.makedirs("dataset", exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(accepted, file, ensure_ascii=False, indent=2)

with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write(f"Original examples: 999\n")
    file.write(f"Accepted examples: {len(accepted)}\n")
    file.write(f"Rejected examples: {999 - len(accepted)}\n")

print("Filtering completed!")
print("Accepted examples:", len(accepted))
print("Rejected examples:", 999 - len(accepted))
print("Output:", OUTPUT_FILE)