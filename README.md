# llm-playground

Week 1 of my journey from Java full-stack engineer to AI engineer.
All free tiers: Gemini + Groq via one OpenAI-compatible client.

## What's here
| File | What it does |
| --- | --- |
| `hello.py` | First LLM calls to Gemini and Groq, with token counts |
| `temperature.py` | Shows how temperature changes answers (0 = same, 1.5 = varied) |
| `cost.py` | Calculates the cost of a call from token usage |
| `chat.py` | CLI chatbot with memory; switch providers with `PROVIDER=gemini` |
| `embed.py` | Turns text into an embedding (3,072 numbers) |
| `similarity.py` | Finds the sentence closest in meaning using cosine similarity |

## What I learned
- LLMs read **tokens**, not words; you pay per token, and output costs more
- Models have **no memory**, so a chatbot re-sends the whole conversation
- **Temperature** controls randomness
- **Embeddings** let you search by meaning, not keywords (the base of RAG)

## Setup
```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# add GEMINI_API_KEY, GROQ_API_KEY, GROQ_MODEL, GEMINI_MODEL to .env
python chat.py
```