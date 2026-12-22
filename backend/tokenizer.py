
import tiktoken


def count_tokens(text):

    encoding = tiktoken.get_encoding("cl100k_base")

    return len(encoding.encode(text))


def calculate_token_savings(original_prompt, optimized_prompt):

    original_tokens = count_tokens(original_prompt)

    optimized_tokens = count_tokens(optimized_prompt)

    tokens_saved = original_tokens - optimized_tokens

    if original_tokens > 0:
        reduction_percentage = (
            tokens_saved / original_tokens
        ) * 100
    else:
        reduction_percentage = 0

    return {
        "original_tokens": original_tokens,
        "optimized_tokens": optimized_tokens,
        "tokens_saved": tokens_saved,
        "reduction_percentage": round(reduction_percentage, 2)
    }
