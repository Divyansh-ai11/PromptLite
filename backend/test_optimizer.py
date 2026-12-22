
from optimizer import clean_prompt

original_prompt = """
    I am a beginner in Python.

    Please explain Python dictionaries.
       Use simple language.
"""

optimized_prompt = clean_prompt(original_prompt)

print("Original Prompt:")
print(original_prompt)

print("\nCleaned Prompt:")
print(optimized_prompt)
