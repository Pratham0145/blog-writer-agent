import re
from datetime import date
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from src.editor import edit_draft
from src.researcher import research
from src.reviewer import review_draft
from src.scout import mark_covered, pick_topic
from src.writer import write_draft

MAX_REVISIONS = 2


class BlogState(TypedDict, total=False):
    topic: str
    notes: str
    draft: str
    feedback: str
    revisions: int
    final: str
    path: str


def scout_node(state: BlogState) -> dict:
    if state.get("topic"):
        print(f"[scout] Using given topic: {state['topic']}")
        return {}
    topic = pick_topic()
    print(f"[scout] Picked topic: {topic}")
    return {"topic": topic}


def research_node(state: BlogState) -> dict:
    print("[research] Searching the web...")
    return {"notes": research(state["topic"])}


def write_node(state: BlogState) -> dict:
    print("[write] Writing draft...")
    draft = write_draft(
        state["topic"],
        state["notes"],
        feedback=state.get("feedback", ""),
        previous_draft=state.get("draft", ""),
    )
    return {"draft": draft}


def review_node(state: BlogState) -> dict:
    print("[review] Checking draft against research...")
    result = review_draft(state["notes"], state["draft"])
    print(f"[review] Result: {result[:120]}")
    return {"feedback": result, "revisions": state.get("revisions", 0) + 1}


def route_after_review(state: BlogState) -> str:
    passed = state["feedback"].upper().startswith("PASS")
    if passed or state["revisions"] > MAX_REVISIONS:
        return "edit"
    return "write"


def edit_node(state: BlogState) -> dict:
    print("[edit] Polishing and adding SEO...")
    return {"final": edit_draft(state["topic"], state["draft"])}


def save_node(state: BlogState) -> dict:
    text = state["final"].strip()
    text = re.sub(r"^```(?:markdown|md)?\s*\n", "", text)  # strip code fences
    text = re.sub(r"\n```\s*$", "", text)

    slug = re.sub(r"[^a-z0-9]+", "-", state["topic"].lower()).strip("-")[:60]
    path = Path("posts") / f"{date.today()}-{slug}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(text, encoding="utf-8")

    mark_covered(state["topic"])
    print(f"[save] Saved to {path}")
    return {"path": str(path)}


def build_graph():
    g = StateGraph(BlogState)
    g.add_node("scout", scout_node)
    g.add_node("research", research_node)
    g.add_node("write", write_node)
    g.add_node("review", review_node)
    g.add_node("edit", edit_node)
    g.add_node("save", save_node)

    g.add_edge(START, "scout")
    g.add_edge("scout", "research")
    g.add_edge("research", "write")
    g.add_edge("write", "review")
    g.add_conditional_edges("review", route_after_review, {"write": "write", "edit": "edit"})
    g.add_edge("edit", "save")
    g.add_edge("save", END)
    return g.compile()