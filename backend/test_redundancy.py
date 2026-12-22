
from redundancy import detect_redundancy


original_prompt = """
I want you to explain Python dictionaries.
Please note that Python dictionaries store key-value pairs.
I want you to explain Python dictionaries.
It is important to mention that dictionaries are mutable.
"""

optimized_prompt = detect_redundancy(original_prompt)

print("ORIGINAL PROMPT:")
print(original_prompt)

print("\nOPTIMIZED PROMPT:")
print(optimized_prompt)
