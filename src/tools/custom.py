from smolagents import tool


@tool
def summarize_text(text: str, max_words: int = 150) -> str:
    """Summarize a long piece of text into a concise summary.

    Args:
        text: The full text to summarize.
        max_words: Maximum length of the summary in words (default: 150).
    """
    # In practice, call a lightweight LLM here with a focused prompt.
    # The key is that this call is isolated from the main agent's context.
    # ... call your model and return the summary ...

    return f"Summarize the following in under {max_words} words:\n\n{text}"
