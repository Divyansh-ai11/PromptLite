
from analyzer import analyze_prompt


prompt = """
I am a beginner in Python.
Explain Python dictionaries in simple language.
Provide an example.
Include a table of common dictionary methods.
Never use complicated technical terms.
"""

result = analyze_prompt(prompt)

print("\nPROMPT ANALYSIS")
print("----------------------")

for key, value in result.items():
    print(f"\n{key}:")
    print(value)
