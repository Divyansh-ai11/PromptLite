
from llm_client import optimize_with_llm


def test_llm_connection_manually():
    """
    Run this test manually only when you want
    to check the live Gemini API connection.
    """
    prompt = "Explain Python loops with examples."

    result = optimize_with_llm(prompt, "balanced")

    assert isinstance(result, str)
    assert len(result) > 0

    print("Gemini API connection successful.")
