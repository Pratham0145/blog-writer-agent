from src.llm import ask_llm

if __name__ == "__main__":
    topic = input("Enter a blog topic: ")
    print(ask_llm(f"Give 3 blog title ideas about: {topic}"))