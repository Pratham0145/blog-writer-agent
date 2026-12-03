import os
import time
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env", override=True)

api_key = os.getenv("GROQ_API_KEY", "").strip()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key,
)

MODEL = "openai/gpt-oss-120b"


def ask_llm(prompt: str, system: str = "You are a helpful assistant.", retries: int = 4) -> str:
    for attempt in range(retries):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt},
                ],
            )
            return response.choices[0].message.content
        except RateLimitError:
            wait = 10 * (attempt + 1)
            print(f"Rate limited, waiting {wait}s...")
            time.sleep(wait)
    raise RuntimeError("LLM failed after retries (rate limit)")