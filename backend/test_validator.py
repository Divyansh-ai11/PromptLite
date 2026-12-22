
from validator import validate_prompt


original_prompt = """
I am a beginner in Python.
Explain Python dictionaries in simple language.
Provide an example.
Explain every line of code.
"""

optimized_prompt = """
Explain Python dictionaries to a beginner
using simple language. Include an example
and explain every line of code.
"""

result = validate_prompt(
    original_prompt,
    optimized_prompt
)

print("VALIDATION RESULT:")
print(result)
