import sys
import json
from pathlib import Path

from app.analyzer import analyze_log

dataset_name = (
    sys.argv[1] if len(sys.argv) > 1 else "pipeline_logs.json"
)

DATASET_PATH = Path(__file__).parent / "datasets" / dataset_name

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


print("\nClassification metrics:")

categories = ["Dependency", "Authentication", "Network", "Build", "Unknown"]

total_precision = 0
total_recall = 0
total_f1 = 0

print(
    f"{'Category':<18}"
    f"{'Precision':<15}"
    f"{'Recall':<15}"
    f"{'F1-score':<15}"
)

for category in categories:

    true_positive = confusion_matrix.get(category, {}).get(category, 0)

    actual_total = sum(confusion_matrix.get(category, {}).values())

    predicted_total = sum(
        confusion_matrix.get(actual, {}).get(category, 0)
        for actual in categories
    )

    precision = (
        true_positive / predicted_total
        if predicted_total > 0 else 0
    )

    recall = (
        true_positive / actual_total
        if actual_total > 0 else 0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall > 0 else 0
    )

    total_precision += precision
    total_recall += recall
    total_f1 += f1_score

    print(
        f"{category:<18}"
        f"{precision * 100:<15.2f}"
        f"{recall * 100:<15.2f}"
        f"{f1_score * 100:<15.2f}"
    )

print("\nMacro Average:")

print(f"Precision: {(total_precision / len(categories)) * 100:.2f}%")
print(f"Recall:    {(total_recall / len(categories)) * 100:.2f}%")
print(f"F1-score:  {(total_f1 / len(categories)) * 100:.2f}%")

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