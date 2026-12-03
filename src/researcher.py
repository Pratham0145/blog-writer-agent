import os
import time

import requests
from ddgs import DDGS

from src.llm import ask_llm

BACKENDS = ["duckduckgo", "brave", "bing", "auto"]


def search_tavily(query: str, max_results: int) -> list[dict]:
    key = os.getenv("TAVILY_API_KEY", "").strip()
    if not key:
        return []
    try:
        r = requests.post(
            "https://api.tavily.com/search",
            headers={"Authorization": f"Bearer {key}"},
            json={"query": query, "max_results": max_results, "search_depth": "basic"},
            timeout=30,
        )
        r.raise_for_status()
        return [
            {"title": x.get("title"), "body": x.get("content"), "href": x.get("url")}
            for x in r.json().get("results", [])
        ]
    except Exception as e:
        print(f"[research] Tavily failed: {type(e).__name__}")
        return []


def search_web(topic: str, max_results: int = 5) -> list[dict]:
    """Try Tavily first, then several free search backends, before giving up."""
    query = " ".join(topic.split()[:12])  # keep the query short
    results = search_tavily(query, max_results)
    if results:
        return results
    for backend in BACKENDS:
        for attempt in range(2):
            try:
                with DDGS(timeout=20) as ddgs:
                    results = list(ddgs.text(query, max_results=max_results, backend=backend))
                if results:
                    return results
            except Exception as e:
                print(f"[research] {backend} failed (try {attempt + 1}): {type(e).__name__}")
                time.sleep(2)
    return []


def research(topic: str) -> str:
    results = search_web(topic)

    if not results:
        # Stop the pipeline instead of writing a blog from nothing
        raise RuntimeError(f"No search results for topic: {topic}")

    sources = "\n\n".join(
        f"Title: {r.get('title')}\nSnippet: {r.get('body')}\nLink: {r.get('href')}"
        for r in results
    )

    prompt = (
        f"Topic: {topic}\n\n"
        f"Search results:\n{sources}\n\n"
        "From these results, write 6-8 key research points that would help "
        "someone write a blog post on this topic. Use short bullet points. "
        "Copy dates, numbers and names exactly. Mention the source link for each point."
    )

    return ask_llm(
        prompt,
        system="You are a research assistant. Use only the given search results.",
    )