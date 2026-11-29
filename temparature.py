import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)
PROMPT = "Give me a one-line name idea for a coffee shop."

for temp in [0, 1.5]:
    print(f"\n--- temperature={temp} ---")
    for i in range(3):
        resp = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL"),
            messages=[{"role": "user", "content": PROMPT}],
            temperature=temp,
        )
        print(resp.choices[0].message.content.strip())