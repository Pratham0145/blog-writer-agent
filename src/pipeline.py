import argparse

from src.graph import build_graph


def run(topic: str | None = None) -> str:
    app = build_graph()
    initial = {"topic": topic} if topic else {}
    result = app.invoke(initial)
    return result["path"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", help="Skip the scout and write about this topic")
    parser.add_argument("--diagram", action="store_true", help="Print the graph as Mermaid")
    args = parser.parse_args()

    if args.diagram:
        print(build_graph().get_graph().draw_mermaid())
    else:
        print(f"\nDone: {run(args.topic)}")