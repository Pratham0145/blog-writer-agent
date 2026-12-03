from src.llm import ask_llm


def write_draft(topic: str, research_notes: str) -> str:
    """Turn research notes into a first blog draft."""
    prompt = (
        f"Topic: {topic}\n\n"
        f"Research notes:\n{research_notes}\n\n"
        "Write a first draft of a blog post (about 600-800 words) using these notes.\n"
        "Structure:\n"
        "- A catchy title\n"
        "- A short hook introduction\n"
        "- 3 to 4 sections with clear headings\n"
        "- A short conclusion\n\n"
        "Rules: use a friendly, clear tone, avoid jargon, and do not invent "
        "facts that are not in the notes."
    )

    return ask_llm(
        prompt,
        system="You are a skilled blog writer who writes clear, engaging posts.",
    )