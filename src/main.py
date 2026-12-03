from src.researcher import research
from src.writer import write_draft

if __name__ == "__main__":
    topic = input("Enter a blog topic: ")

    print("\nResearching...\n")
    notes = research(topic)
    print(notes)

    print("\nWriting draft...\n")
    draft = write_draft(topic, notes)
    print(draft)