import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# override=True makes .env win over any existing system variable
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env", override=True)

api_key = os.getenv("GROQ_API_KEY", "").strip()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key,
)

MODEL = "openai/gpt-oss-120b"



def ask_llm(prompt: str, system: str = "You are a helpful assistant.") -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content