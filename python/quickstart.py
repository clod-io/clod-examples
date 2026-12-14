"""CLōD quickstart with the OpenAI Python SDK.

Set CLOD_API_KEY, and CLOD_MODEL to an id from https://app.clod.io/models
(free models are marked there).
"""
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["CLOD_API_KEY"],
    base_url=os.environ.get("CLOD_BASE_URL", "https://api.clod.io/v1"),
)
MODEL = os.environ.get("CLOD_MODEL", "YOUR_MODEL_ID")

resp = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "In one sentence, what is an inference API?"}],
)
print(resp.choices[0].message.content)
