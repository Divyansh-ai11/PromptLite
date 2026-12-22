

from analyzer import analyze_prompt
from redundancy import detect_redundancy
from llm_client import optimize_with_llm
from validator import validate_prompt
from tokenizer import calculate_token_savings


def optimize_prompt(prompt, mode="balanced"):

    analysis = analyze_prompt(prompt)

    cleaned_prompt = detect_redundancy(prompt)

    optimized_prompt = optimize_with_llm(
        cleaned_prompt,
        mode
    )

    validation = validate_prompt(
        prompt,
        optimized_prompt
    )

    if not validation["is_valid"]:
        final_prompt = prompt
        optimization_status = "Rejected: Validation failed"

    elif len(optimized_prompt) > len(prompt) * 1.10:
        final_prompt = prompt
        optimization_status = "Rejected: Output too long"

    else:
        final_prompt = optimized_prompt
        optimization_status = "Accepted"

    token_results = calculate_token_savings(
        prompt,
        final_prompt
    )

    return {
        "analysis": analysis,
        "optimized_prompt": final_prompt,
        "validation": validation,
        "status": optimization_status,
        "token_results": token_results
    }
