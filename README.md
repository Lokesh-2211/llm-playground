# llm-playground

Week 1 of my AI engineering roadmap: calling LLM APIs from Python.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # then paste your keys
python hello.py
```

## Progress
- [x] Day 1: first calls to Gemini + Groq (free tiers) via one OpenAI-compatible client
- [ ] Temperature experiments
- [ ] CLI chat with history + cost per turn
- [ ] Provider switch flag
- [ ] Embeddings + nearest-neighbor search
