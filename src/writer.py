from src.llm import ask_llm


def write_draft(
    topic: str,
    research_notes: str,
    feedback: str = "",
    previous_draft: str = "",
) -> str:
    prompt = (
        f"Topic: {topic}\n\n"
        f"Research notes:\n{research_notes}\n\n"
        "Write a blog post (about 600-800 words) using these notes.\n\n"
        "Structure:\n"
        "- One title as a single '# ' heading line (not bold, not repeated)\n"
        "- A short hook introduction\n"
        "- 3 to 4 sections with '## ' headings\n"
        "- A short conclusion\n"
        "- A 'Sources' section listing the links from the notes\n\n"
        "Rules:\n"
        "- Friendly, clear tone, avoid jargon.\n"
        "- Copy all dates, numbers and names EXACTLY from the notes.\n"
        "- If a date or number is unclear or conflicts, leave it out.\n"
        "- Do not state any fact that is not in the notes.\n"
        "- Attribute self-reported claims ('according to the project's README'), "
        "never state them as fact."
    )
    if feedback and previous_draft:
        prompt += (
            f"\n\nPREVIOUS DRAFT:\n{previous_draft}\n\n"
            f"A reviewer found these problems. Fix them in the new version:\n{feedback}"
        )

    return ask_llm(
        prompt,
        system="You are a careful blog writer who writes clear, engaging posts and never invents facts.",
    )