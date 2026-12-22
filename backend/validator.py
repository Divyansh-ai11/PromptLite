

import re


IMPORTANT_KEYWORDS = {
    "beginner",
    "simple",
    "example",
    "explain",
    "code",
    "every",
    "line",
    "python",
    "table",
    "format",
    "must",
    "never",
    "only",
    "each",
    "step",
    "compare",
    "comparison"
}


def extract_keywords(prompt):
    words = re.findall(r"\b[a-zA-Z]+\b", prompt.lower())
    return set(words)


def detect_requirements(prompt):
    text = prompt.lower()
    requirements = set()

    if "code" in text or "program" in text:
        requirements.add("code")

    if "example" in text or "examples" in text:
        requirements.add("examples")

    if "explain every line" in text or "explain each line" in text:
        requirements.add("line_by_line_explanation")

    if "table" in text:
        requirements.add("table")

    if "bullet points" in text:
        requirements.add("bullet_points")

    if "step by step" in text or "step-by-step" in text:
        requirements.add("step_by_step")

    if "beginner" in text:
        requirements.add("beginner_friendly")

    if "simple english" in text:
        requirements.add("simple_english")

    return requirements


def validate_prompt(original_prompt, optimized_prompt):

    original_words = extract_keywords(original_prompt)
    optimized_words = extract_keywords(optimized_prompt)

    required_words = original_words.intersection(IMPORTANT_KEYWORDS)
    missing_keywords = required_words - optimized_words

    original_requirements = detect_requirements(original_prompt)
    optimized_requirements = detect_requirements(optimized_prompt)

    missing_requirements = (
        original_requirements - optimized_requirements
    )

    is_valid = (
        len(missing_keywords) == 0
        and len(missing_requirements) == 0
    )

    return {
        "is_valid": is_valid,
        "missing_keywords": sorted(missing_keywords),
        "missing_requirements": sorted(missing_requirements)
    }
