
from pipeline import optimize_prompt


original_prompt = """
I am a beginner in Python.

I want you to explain Python dictionaries
in very simple language.

Please provide an example and explain
every line of the code.

I don't have much programming experience.
"""

result = optimize_prompt(
    original_prompt,
    mode="balanced"
)


print("\n========== PROMPTLITE RESULT ==========")

print("\nOPTIMIZED PROMPT:")
print(result["optimized_prompt"])

print("\nVALIDATION:")
print(result["validation"])

print("\nSTATUS:")
print(result["status"])

print("\nTOKEN ANALYSIS:")

for key, value in result["token_results"].items():
    print(f"{key}: {value}")

print("\n=======================================")
