import json
import re
import time
from datetime import date
from pathlib import Path

import requests
from ddgs import DDGS

from src.llm import ask_llm


PROMO = re.compile(
    r"\b(launch(es|ed)?|announces?|unveils?|introduces?|raises?|funding|partners? with|acquires?)\b",
    re.I,
)


def clean_title(t: str) -> str:
    t = re.sub(r"[\s\-–—|.…]+$", "", t.strip())          # remove trailing "-..." junk
    t = re.sub(r"\s+[-–—|]\s+[^-–—|]{2,40}$", "", t)      # remove " - Publisher"
    return t.strip()


TOPICS_FILE = Path("data/topics.json")


def load_covered() -> list[dict]:
    if TOPICS_FILE.exists():
        return json.loads(TOPICS_FILE.read_text(encoding="utf-8"))
    return []


def mark_covered(topic: str) -> None:
    covered = load_covered()
    covered.append({"topic": topic, "date": str(date.today())})
    TOPICS_FILE.parent.mkdir(exist_ok=True)
    TOPICS_FILE.write_text(json.dumps(covered, indent=2), encoding="utf-8")


def fetch_candidates() -> list[str]:
    titles: list[str] = []
    since = int(time.time()) - 3 * 24 * 3600

    # Source 1: Hacker News (last 3 days, AI stories with some traction)
    try:
        r = requests.get(
            "https://hn.algolia.com/api/v1/search",
            params={
                "query": "AI",
                "tags": "story",
                "numericFilters": f"created_at_i>{since},points>20",
                "hitsPerPage": 25,
            },
            timeout=15,
        )
        r.raise_for_status()
        titles += [h["title"] for h in r.json().get("hits", []) if h.get("title")]
    except Exception as e:
        print(f"HN fetch failed: {e}")

    # Source 2: web news search (past week)
    try:
        with DDGS() as ddgs:
            for n in ddgs.news("artificial intelligence", max_results=15, timelimit="w"):
                if n.get("title"):
                    titles.append(n["title"])
    except Exception as e:
        print(f"News search failed: {e}")

    seen, unique = set(), []
    for t in (clean_title(x) for x in titles):
        if t and t.lower() not in seen:
            seen.add(t.lower())
            unique.append(t)

    filtered = [t for t in unique if not PROMO.search(t)]
    return filtered or unique   # if everything looked promotional, keep all


def pick_topic() -> str:
    candidates = fetch_candidates()
    if not candidates:
        raise RuntimeError("No topic candidates found")

    covered = [c["topic"] for c in load_covered()][-30:]
    numbered = "\n".join(f"{i}. {t}" for i, t in enumerate(candidates))

    prompt = (
        "Candidate AI news headlines:\n"
        f"{numbered}\n\n"
        "Already covered topics (do NOT pick anything similar):\n"
        f"{covered if covered else 'none'}\n\n"
        "Pick the ONE headline that would make the best blog post for AI engineers: "
        "timely, practical, and explainable. Reply with ONLY its number."
    )
    answer = ask_llm(prompt, system="You are an editor choosing blog topics.")
    match = re.search(r"\d+", answer)
    index = int(match.group()) if match else 0
    if index >= len(candidates):
        index = 0
    return candidates[index]