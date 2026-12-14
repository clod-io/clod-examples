"""Embeddings (POST /v1/embeddings)."""
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["CLOD_API_KEY"], base_url="https://api.clod.io/v1")

out = client.embeddings.create(
    model=os.environ.get("CLOD_EMBEDDING_MODEL", "YOUR_EMBEDDING_MODEL_ID"),
    input=["CLōD is an inference API.", "Vancouver is rainy."],
)
print(len(out.data), "vectors of length", len(out.data[0].embedding))
