

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = PROJECT_ROOT / "backend"

sys.path.insert(0, str(BACKEND_DIR))

from pipeline import optimize_prompt


DATASET_PATH = PROJECT_ROOT / "evaluation" / "dataset.json"
OUTPUT_PATH = PROJECT_ROOT / "evaluation" / "results.json"

TEST_LIMIT = 3
TEST_MODE = "light"


with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)


selected_prompts = dataset[:TEST_LIMIT]
results = []

print("PROMPTLITE LOW-COST EVALUATION")
print("=" * 40)


for item in selected_prompts:

    print(f"\nProcessing prompt {item['id']}")

    evaluation_result = {
        "id": item["id"],
        "category": item["category"],
        "mode": TEST_MODE
    }

    try:
        result = optimize_prompt(
            item["prompt"],
            mode=TEST_MODE
        )

        token_data = result["token_results"]

        evaluation_result.update({
            "original_tokens": token_data["original_tokens"],
            "optimized_tokens": token_data["optimized_tokens"],
            "tokens_saved": token_data["tokens_saved"],
            "reduction_percentage": token_data["reduction_percentage"],
            "validation": result["validation"]["is_valid"],
            "status": result["status"],
            "error": None
        })

        print("Status:", result["status"])
        print("Tokens saved:", token_data["tokens_saved"])

    except Exception as error:
        evaluation_result.update({
            "status": "Failed",
            "error": str(error)
        })

        print("ERROR:", error)

    results.append(evaluation_result)


with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4)


print("\nEVALUATION FINISHED")
print("Prompts selected:", len(selected_prompts))
print("Results recorded:", len(results))
print("Results saved:", OUTPUT_PATH)
