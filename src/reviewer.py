from src.llm import ask_llm


def review_draft(notes: str, draft: str) -> str:
    prompt = (
        f"Research notes:\n{notes}\n\n"
        f"Blog draft:\n{draft}\n\n"
        "Check the draft:\n"
        "1. Is every factual claim supported by the research notes?\n"
        "2. Is the structure clear, with intro, sections and conclusion?\n\n"
        "Reply with exactly 'PASS' if both are true. Otherwise reply with "
        "'REVISE:' followed by a short numbered list of the problems."
    )
    return ask_llm(
        prompt,
        system="You are a strict fact-checking editor.",
    ).strip()