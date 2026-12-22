

import json
from pathlib import Path
from collections import defaultdict


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_PATH = PROJECT_ROOT / "evaluation" / "results.json"


with open(RESULTS_PATH, "r", encoding="utf-8") as file:
    results = json.load(file)


if not results:
    raise ValueError("No evaluation results found.")


successful = [
    item for item in results
    if "original_tokens" in item and "optimized_tokens" in item
]

failed = [
    item for item in results
    if item.get("status") == "Failed"
]

total_prompts = len(results)
successful_prompts = len(successful)
failed_prompts = len(failed)

valid_prompts = sum(
    1 for item in successful
    if item.get("validation") is True
)

validation_rate = (
    valid_prompts / successful_prompts * 100
    if successful_prompts else 0
)

accepted_prompts = sum(
    1 for item in successful
    if item.get("status") == "Accepted"
)

acceptance_rate = (
    accepted_prompts / successful_prompts * 100
    if successful_prompts else 0
)

total_original_tokens = sum(
    item["original_tokens"] for item in successful
)

total_optimized_tokens = sum(
    item["optimized_tokens"] for item in successful
)

total_tokens_saved = (
    total_original_tokens - total_optimized_tokens
)

overall_reduction = (
    total_tokens_saved / total_original_tokens * 100
    if total_original_tokens else 0
)

average_reduction = (
    sum(item["reduction_percentage"] for item in successful)
    / successful_prompts
    if successful_prompts else 0
)

category_stats = defaultdict(list)

for item in successful:
    category_stats[item["category"]].append(item)

print("\nPROMPTLITE EVALUATION REPORT")
print("=" * 45)

print("Total prompts:", total_prompts)
print("Successful evaluations:", successful_prompts)
print("Failed evaluations:", failed_prompts)

print("\nVALIDATION")
print("Valid prompts:", valid_prompts)
print("Validation rate:", round(validation_rate, 2), "%")

print("\nOPTIMIZATION")
print("Accepted prompts:", accepted_prompts)
print("Acceptance rate:", round(acceptance_rate, 2), "%")

print("\nTOKEN STATISTICS")
print("Original tokens:", total_original_tokens)
print("Optimized tokens:", total_optimized_tokens)
print("Tokens saved:", total_tokens_saved)
print("Overall token reduction:", round(overall_reduction, 2), "%")
print("Average prompt reduction:", round(average_reduction, 2), "%")

print("\nCATEGORY ANALYSIS")

for category, items in sorted(category_stats.items()):

    original = sum(item["original_tokens"] for item in items)
    optimized = sum(item["optimized_tokens"] for item in items)

    saved = original - optimized

    reduction = (
        saved / original * 100
        if original else 0
    )

    print(f"\n{category}")
    print("Prompts:", len(items))
    print("Tokens saved:", saved)
    print("Token reduction:", round(reduction, 2), "%")

print("=" * 45)

