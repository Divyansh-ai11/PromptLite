

import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")


client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(
        timeout=30000
    )
)


def optimize_with_llm(prompt, mode="balanced"):

    mode_instructions = {
        "light": """
        Make small but meaningful improvements.
        Remove unnecessary words and repeated information.
        Improve clarity without unnecessarily changing the structure.
        Preserve every important requirement.
        """,

        "balanced": """
        Rewrite the prompt to make it clear, concise, and well-structured.
        Remove repetition, unnecessary explanations, and filler words.
        Combine related instructions where appropriate.
        Preserve all important context, instructions, constraints, and output requirements.
        """,

        "aggressive": """
        Make the prompt substantially shorter and more efficient.
        Remove redundant context, repetition, and unnecessary wording.
        Combine related requirements into concise instructions.
        Preserve the original intent and every essential constraint.
        Never remove information necessary to produce the requested output.
        """
    }

    if mode not in mode_instructions:
        raise ValueError("Invalid optimization mode")

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=f"""
        You are an expert prompt optimization assistant.

        Optimization mode: {mode.upper()}

        Instructions:
        {mode_instructions[mode]}

        Always preserve:
        - Original intent
        - Important context
        - Instructions
        - Constraints
        - Output requirements

        Return only the optimized prompt.

IMPORTANT RULES:
- Prefer fewer words and fewer tokens than the original.
- Do not convert a short prompt into a lengthy structured prompt.
- Do not add headings, explanations, or examples that were not requested.
- Combine related instructions into concise sentences.
- Preserve every original requirement.
- If meaningful compression is not possible, return the original prompt unchanged.

        ORIGINAL PROMPT:
        {prompt}
        """
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text.strip()


