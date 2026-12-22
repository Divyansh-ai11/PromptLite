
import json
from pathlib import Path
from collections import defaultdict


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_PATH = PROJECT_ROOT / "evaluation" / "results.json"

with open(RESULTS_PATH, "r", encoding="utf-8") as file:
    results = json.load(file)

if not results:
    raise ValueError("No evaluation results found.")


categories = defaultdict(list)

for item in results:
    categories[item["category"]].append(item)


print("\nCATEGORY-WISE PERFORMANCE")
print("=" * 65)

for category, items in categories.items():

    total = len(items)

    original_tokens = sum(
        item["original_tokens"] for item in items
    )

    optimized_tokens = sum(
        item["optimized_tokens"] for item in items
    )

    saved_tokens = original_tokens - optimized_tokens

    reduction = (
        (saved_tokens / original_tokens) * 100
        if original_tokens > 0 else 0
    )

    valid = sum(
        1 for item in items if item["validation"]
    )

    validation_rate = (valid / total) * 100

    print(f"\nCategory: {category}")
    print("Prompts:", total)
    print("Tokens saved:", saved_tokens)
    print("Token reduction:", round(reduction, 2), "%")
    print("Validation rate:", round(validation_rate, 2), "%")

print("\n" + "=" * 65)
