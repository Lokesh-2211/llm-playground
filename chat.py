import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

PROVIDER = os.getenv("PROVIDER", "groq")   # which AI to use

if PROVIDER == "gemini":
    client = OpenAI(
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        api_key=os.getenv("GEMINI_API_KEY"),
    )
    MODEL = os.getenv("GEMINI_MODEL")
else:
    client = OpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=os.getenv("GROQ_API_KEY"),
    )
    MODEL = os.getenv("GROQ_MODEL")

print(f"Using {PROVIDER} ({MODEL})")



messages = []   # the conversation memory

while True:
    user_input = input("You: ")
    if user_input == "quit":
        break

    messages.append({"role": "user", "content": user_input})

    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )
    reply = resp.choices[0].message.content
    print("AI:", reply)

    messages.append({"role": "assistant", "content": reply})