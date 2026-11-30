import os
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GEMINI_API_KEY"),
)

def embed(text):
    resp = client.embeddings.create(model="gemini-embedding-001", input=text)
    return np.array(resp.data[0].embedding)

def similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

question = "How do I reset my password?"
sentences = [
    "Steps to recover your login credentials",
    "Kafka is a streaming platform",
    "I forgot my account password",
    "The weather is sunny today",
]

q = embed(question)
for s in sentences:
    score = similarity(q, embed(s))
    print(f"{score:.3f}  {s}")