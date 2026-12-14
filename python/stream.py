"""Streaming chat completion."""
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["CLOD_API_KEY"], base_url="https://api.clod.io/v1")

stream = client.chat.completions.create(
    model=os.environ.get("CLOD_MODEL", "YOUR_MODEL_ID"),
    messages=[{"role": "user", "content": "Count from 1 to 5."}],
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
