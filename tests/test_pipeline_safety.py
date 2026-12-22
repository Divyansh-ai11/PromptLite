
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

from pipeline import optimize_prompt


def test_original_retained_when_optimized_prompt_is_too_long():

    original_prompt = "Explain Python loops."

    longer_prompt = (
        "Please provide a very detailed explanation "
        "of Python loops with multiple examples."
    )

    with patch("pipeline.optimize_with_llm", return_value=longer_prompt):
        with patch(
            "pipeline.validate_prompt",
            return_value={
                "is_valid": True,
                "missing_keywords": [],
                "missing_requirements": []
            }
        ):
            result = optimize_prompt(original_prompt)

    assert result["optimized_prompt"] == original_prompt
    assert result["status"] == "Rejected: Output too long"

    print("PASS: Original retained when optimized output is too long.")


def test_original_retained_when_validation_fails():

    original_prompt = "Explain Python loops."

    with patch("pipeline.optimize_with_llm", return_value="Python loops"):
        with patch(
            "pipeline.validate_prompt",
            return_value={
                "is_valid": False,
                "missing_keywords": ["explain"],
                "missing_requirements": []
            }
        ):
            result = optimize_prompt(original_prompt)

    assert result["optimized_prompt"] == original_prompt
    assert result["status"] == "Rejected: Validation failed"

    print("PASS: Original retained when validation fails.")


if __name__ == "__main__":
    test_original_retained_when_optimized_prompt_is_too_long()
    test_original_retained_when_validation_fails()
