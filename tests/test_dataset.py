
import json
from pathlib import Path

import pytest

from app.analyzer import analyze_log


DATASET_PATH = Path(__file__).parent.parent / "datasets" / "pipeline_logs.json"


with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)


@pytest.mark.parametrize("entry", dataset, ids=lambda entry: f"example_{entry['id']}")
def test_dataset_classification(entry):
    result = analyze_log(entry["log"])

    assert result["category"] == entry["category"], (
        f"\nExample ID: {entry['id']}"
        f"\nExpected: {entry['category']}"
        f"\nActual: {result['category']}"
        f"\nReason: {entry['reason']}"
    )
