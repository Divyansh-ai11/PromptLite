
from tokenizer import calculate_token_savings


original_prompt = """
I want you to explain Python dictionaries in very simple language.
Please provide an example and explain every line of the code.
I am a beginner and don't have much programming experience.
"""

optimized_prompt = """
Explain Python dictionaries to a beginner using simple language.
Include an example and explain every line of code.
"""

result = calculate_token_savings(
    original_prompt,
    optimized_prompt
)

print("\nTOKEN ANALYSIS")
print("----------------------")

for key, value in result.items():
    print(f"{key}: {value}")
