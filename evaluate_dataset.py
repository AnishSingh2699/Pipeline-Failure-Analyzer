import json
from pathlib import Path

from app.analyzer import analyze_log


DATASET_PATH = Path(__file__).parent / "datasets" / "pipeline_logs.json"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

correct = 0
incorrect = 0
category_results = {}
confusion_matrix = {}
misclassified = []

for entry in dataset:
    result = analyze_log(entry["log"])

    actual = entry["category"]
    predicted = result["category"]

    if actual not in confusion_matrix:
        confusion_matrix[actual] = {}

    if predicted not in confusion_matrix[actual]:
        confusion_matrix[actual][predicted] = 0

    confusion_matrix[actual][predicted] += 1

    category = entry["category"]

    if category not in category_results:
        category_results[category] = {"correct": 0, "total": 0}

    category_results[category]["total"] += 1

    if result["category"] == entry["category"]:
        correct += 1
        category_results[category]["correct"] += 1
    else:
        incorrect += 1

        misclassified.append({
        "id": entry["id"],
        "expected": actual,
        "predicted": predicted,
    })

print(f"Total examples: {len(dataset)}")
print(f"Correct predictions: {correct}")
print(f"Incorrect predictions: {incorrect}")

accuracy = (correct / len(dataset)) * 100

print(f"Accuracy: {accuracy:.2f}%")

print("\nCategory-wise accuracy:")

for category, results in category_results.items():
    category_accuracy = (
        results["correct"] / results["total"]
    ) * 100

    print(
        f"{category}: {results['correct']}/{results['total']} "
        f"({category_accuracy:.2f}%)"
    )


print("\nConfusion matrix:")

categories = ["Dependency", "Authentication", "Network", "Build", "Unknown"]

header = "Actual / Predicted".ljust(22)

for category in categories:
    header += category.ljust(18)

print(header)

for actual in categories:
    row = actual.ljust(22)

    for predicted in categories:
        count = confusion_matrix.get(actual, {}).get(predicted, 0)
        row += str(count).ljust(18)

    print(row)


print("\nMisclassified examples:")

if misclassified:
    for example in misclassified:
        print(
            f"ID: {example['id']} | "
            f"Expected: {example['expected']} | "
            f"Predicted: {example['predicted']}"
        )
else:
    print("No misclassified examples.")