import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

text = "Lokesh is 28 years old and works as a Java developer in McKinney."

resp = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=[{
        "role": "user",
        "content": f"Extract name, age, job and city from this text. "
                   f"Reply only in JSON.\n\nText: {text}",
    }],
    response_format={"type": "json_object"},   # force JSON
)

raw = resp.choices[0].message.content
print("Raw reply:", raw)

data = json.loads(raw)          # text → Python dictionary
print("Name:", data["name"])
print("Age + 1:", data["age"] + 1)