import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GEMINI_API_KEY"),
)

resp = client.embeddings.create(
    model="gemini-embedding-001",
    input="Kafka is a streaming platform",
)

numbers = resp.data[0].embedding
print("How many numbers:", len(numbers))
#print("First 5:", numbers[:7])

print(numbers)