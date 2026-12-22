
import re


def analyze_prompt(prompt):

    prompt = prompt.strip()

    sentences = re.split(r'(?<=[.!?])\s+', prompt)

    sentences = [sentence.strip() for sentence in sentences if sentence.strip()]

    analysis = {
        "original_prompt": prompt,
        "primary_objective": sentences[0] if sentences else "",
        "context": [],
        "instructions": [],
        "constraints": [],
        "output_requirements": []
    }

    for sentence in sentences:

        lower_sentence = sentence.lower()

        if any(word in lower_sentence for word in ["beginner", "background", "experience", "context"]):
            analysis["context"].append(sentence)

        if any(word in lower_sentence for word in ["explain", "describe", "provide", "show", "include"]):
            analysis["instructions"].append(sentence)

        if any(word in lower_sentence for word in ["must", "should", "only", "never", "without"]):
            analysis["constraints"].append(sentence)

        if any(word in lower_sentence for word in ["format", "table", "bullet", "paragraph", "example"]):
            analysis["output_requirements"].append(sentence)

    return analysis
