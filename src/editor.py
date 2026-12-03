from src.llm import ask_llm


def edit_draft(topic: str, draft: str) -> str:
    """Polish the draft and add SEO elements."""
    prompt = (
        f"Topic: {topic}\n\n"
        f"Draft:\n{draft}\n\n"
        "Edit this blog post:\n"
        "1. Fix grammar, flow and repetition\n"
        "2. Keep the facts exactly as they are, do not add new claims\n"
        "3. Use clear H2 headings\n"
        "4. Make the title SEO-friendly (under 60 characters)\n\n"
        "Return the result in Markdown in this format:\n"
        "---\n"
        "title: <SEO title>\n"
        "meta_description: <under 155 characters>\n"
        "keywords: <5 comma-separated keywords>\n"
        "---\n\n"
        "<the full edited blog post>"
    )

    return ask_llm(
        prompt,
        system="You are a careful editor who improves clarity and SEO without changing facts.",
    )