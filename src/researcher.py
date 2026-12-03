from ddgs import DDGS
from src.llm import ask_llm


def search_web(topic: str, max_results: int = 5) -> list[dict]:
    """Search the web and return title, link and snippet for each result."""
    with DDGS() as ddgs:
        results = ddgs.text(topic, max_results=max_results)
    return list(results)


def research(topic: str) -> str:
    """Search the web and turn the results into key research points."""
    results = search_web(topic)

    if not results:
        return "No search results found."

    sources = "\n\n".join(
        f"Title: {r.get('title')}\nSnippet: {r.get('body')}\nLink: {r.get('href')}"
        for r in results
    )

    prompt = (
        f"Topic: {topic}\n\n"
        f"Search results:\n{sources}\n\n"
        "From these results, write 6-8 key research points that would help "
        "someone write a blog post on this topic. Use short bullet points "
        "and mention the source link for each point."
    )

    return ask_llm(
        prompt,
        system="You are a research assistant. Use only the given search results.",
    )