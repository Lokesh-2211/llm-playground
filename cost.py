import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

INPUT_PRICE = 1.0    # $ per 1M input tokens (example)
OUTPUT_PRICE = 4.0   # $ per 1M output tokens (example)

resp = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=[{"role": "user", "content": "Explain Kafka in 3 sentences."}],
)

tokens_in = resp.usage.prompt_tokens
tokens_out = resp.usage.completion_tokens


cost = (tokens_in * INPUT_PRICE + tokens_out * OUTPUT_PRICE) / 1_000_000

print(f"in={tokens_in} out={tokens_out} cost=${cost:.6f}")