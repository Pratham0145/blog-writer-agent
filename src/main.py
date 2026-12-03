from pathlib import Path

from src.researcher import research
from src.writer import write_draft
from src.editor import edit_draft

if __name__ == "__main__":
    topic = input("Enter a blog topic: ")

    print("\n[1/3] Researching...")
    notes = research(topic)

    print("[2/3] Writing draft...")
    draft = write_draft(topic, notes)

    print("[3/3] Editing...")
    final = edit_draft(topic, draft)

    Path("output").mkdir(exist_ok=True)
    out_file = Path("output") / "blog.md"
    out_file.write_text(final, encoding="utf-8")

    print(f"\nDone! Saved to {out_file}\n")
    print(final)