"""Image generation (POST /v1/images/generations).

Use an image model id from https://app.clod.io/models (free image allowance: 5 a day).
"""
import base64
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["CLOD_API_KEY"], base_url="https://api.clod.io/v1")

img = client.images.generate(
    model=os.environ.get("CLOD_IMAGE_MODEL", "YOUR_IMAGE_MODEL_ID"),
    prompt="A red bicycle leaning on a wet Vancouver street, morning light",
)
item = img.data[0]
if getattr(item, "b64_json", None):
    with open("image.png", "wb") as f:
        f.write(base64.b64decode(item.b64_json))
    print("saved image.png")
else:
    print(item.url)
