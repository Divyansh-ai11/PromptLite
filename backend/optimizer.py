
def clean_prompt(prompt):
    """
    Remove unnecessary spaces and blank lines
    from the input prompt.
    """

    prompt = prompt.strip()

    prompt = " ".join(prompt.split())

    return prompt
