from src.researcher import research

if __name__ == "__main__":
    topic = input("Enter a blog topic: ")
    print("\nResearching...\n")
    print(research(topic))