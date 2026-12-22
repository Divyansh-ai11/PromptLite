
import re


FILLER_PHRASES = [
    "I would like you to",
    "I want you to",
    "Please note that",
    "It is important to mention that",
    "As I mentioned earlier",
    "In my opinion"
]


def remove_filler_phrases(prompt):

    for phrase in FILLER_PHRASES:
        prompt = re.sub(
            re.escape(phrase),
            "",
            prompt,
            flags=re.IGNORECASE
        )

    return prompt


def remove_duplicate_sentences(prompt):

    sentences = re.split(r'(?<=[.!?])\s+', prompt.strip())

    unique_sentences = []
    seen = set()

    for sentence in sentences:

        normalized = sentence.strip().lower()

        if normalized and normalized not in seen:
            seen.add(normalized)
            unique_sentences.append(sentence.strip())

    return " ".join(unique_sentences)


def detect_redundancy(prompt):

    cleaned_prompt = remove_filler_phrases(prompt)

    cleaned_prompt = remove_duplicate_sentences(cleaned_prompt)

    cleaned_prompt = " ".join(cleaned_prompt.split())

    return cleaned_prompt
