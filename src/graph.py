from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from src.editor import edit_draft
from src.researcher import research
from src.reviewer import review_draft
from src.scout import mark_covered, pick_topic
from src.utils import clean_fences, post_basename
from src.visuals import add_visuals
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
    return {"final": clean_fences(edit_draft(state["topic"], state["draft"]))}


def visuals_node(state: BlogState) -> dict:
    print("[visuals] Creating cover, diagram and chart...")
    try:
        final = add_visuals(state["topic"], state["final"], post_basename(state["topic"]))
    except Exception as e:  # visuals must never break the pipeline
        print(f"[visuals] Skipped because of an error: {e}")
        final = state["final"]
    return {"final": final}


def save_node(state: BlogState) -> dict:
    path = Path("posts") / f"{post_basename(state['topic'])}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_text(state["final"], encoding="utf-8")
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
    g.add_node("visuals", visuals_node)
    g.add_node("save", save_node)

    g.add_edge(START, "scout")
    g.add_edge("scout", "research")
    g.add_edge("research", "write")
    g.add_edge("write", "review")
    g.add_conditional_edges("review", route_after_review, {"write": "write", "edit": "edit"})
    g.add_edge("edit", "visuals")
    g.add_edge("visuals", "save")
    g.add_edge("save", END)
    return g.compile()