import os
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
gemini = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GEMINI_API_KEY"),
)

HANDBOOK = """
Leave policy: Employees get 20 days of paid leave per year. Unused leave up to 5 days carries over to the next year.

Remote work: Employees may work remotely up to 3 days a week. Fridays are remote for everyone.

Laptops: Every new employee receives a MacBook Pro on day one. Lost laptops must be reported to IT within 24 hours.

Expenses: Meals during business travel are reimbursed up to $60 per day. Submit receipts within 30 days.

Health insurance: Coverage starts on the first day of the month after joining.
"""

chunks = [c.strip() for c in HANDBOOK.split("\n\n") if c.strip()]
print("Number of chunks:", len(chunks))

def embed(text):
    resp = gemini.embeddings.create(model="gemini-embedding-001", input=text)
    return np.array(resp.data[0].embedding)

chunk_vectors = [embed(c) for c in chunks]
print("Embedded", len(chunk_vectors), "chunks")

def similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def search(question, top_k=2):
    q = embed(question)
    scores = [similarity(q, v) for v in chunk_vectors]
    best = np.argsort(scores)[::-1][:top_k]     # positions of highest scores
    return [chunks[i] for i in best]

groq = OpenAI(base_url="https://api.groq.com/openai/v1", api_key=os.getenv("GROQ_API_KEY"))

def answer(question):
    context = "\n\n".join(search(question))    # glue the top chunks together
    prompt = f"""Answer using ONLY the handbook sections below.
If the answer is not there, say "I don't know."

Handbook sections:
{context}

Question: {question}"""
    resp = groq.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content

while True:
    q = input("\nAsk: ")
    if q == "quit":
        break
    print("Answer:", answer(q))

