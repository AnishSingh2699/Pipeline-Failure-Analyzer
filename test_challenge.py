import json

from app.analyzer import analyze_log

with open("datasets/unseen_logs.json", "r", encoding="utf-8") as file:
    dataset = json.load(file)


for entry in dataset:
    result = analyze_log(entry["log"])

    print(
        f"\nID: {entry['id']}"
        f"\nExpected: {entry['category']}"
        f"\nPredicted: {result['category']}"
        f"\nMatched pattern: {result['matched_pattern']}"
        f"\nEvidence: {result['evidence']}"
    )
