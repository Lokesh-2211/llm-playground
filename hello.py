"""Day 1: first LLM calls using FREE tiers (Gemini + Groq).

Both providers expose OpenAI-compatible endpoints, so one SDK (openai)
talks to both -- only base_url, api_key and model change.
"""
import os
import sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

PROMPT = "Explain Kafka consumer groups in 3 sentences."

PROVIDERS = {
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "key_env": "GEMINI_API_KEY",
        "model": os.getenv("GEMINI_MODEL", "gemini-flash-latest"),
    },
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "key_env": "GROQ_API_KEY",
        "model": os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
    },
    # Optional: fully local, no key needed. Install Ollama, then `ollama pull llama3.2`
    "ollama": {
        "base_url": "http://localhost:11434/v1",
        "key_env": None,
        "model": os.getenv("OLLAMA_MODEL", "llama3.2"),
    },
}


def call(name: str, cfg: dict, prompt: str) -> None:
    api_key = os.getenv(cfg["key_env"]) if cfg["key_env"] else "ollama"
    if not api_key:
        print(f"Skipping {name}: {cfg['key_env']} not set\n")
        return
    # timeout so a slow/blocked provider fails fast instead of hanging
    client = OpenAI(base_url=cfg["base_url"], api_key=api_key, timeout=30, max_retries=0)
    try:
        resp = client.chat.completions.create(
            model=cfg["model"],
            messages=[{"role": "user", "content": prompt}],
        )
    except Exception as e:  # keep going if one provider fails
        print(f"=== {name} FAILED: {e}\n")
        return
    print(f"=== {name} ({cfg['model']}) ===")
    print(resp.choices[0].message.content)
    if resp.usage:
        print(f"[tokens] in={resp.usage.prompt_tokens} out={resp.usage.completion_tokens}")
    print()


def list_models(name: str, cfg: dict) -> None:
    """Print the model ids this key can use -- handy when a model name is wrong."""
    api_key = os.getenv(cfg["key_env"]) if cfg["key_env"] else "ollama"
    client = OpenAI(base_url=cfg["base_url"], api_key=api_key, timeout=30, max_retries=0)
    for m in client.models.list():
        print(m.id)


if __name__ == "__main__":
    # Usage:
    #   python hello.py                 -> all providers
    #   python hello.py groq            -> just one
    #   python hello.py --models gemini -> list available model ids
    args = sys.argv[1:]
    if args and args[0] == "--models":
        list_models(args[1], PROVIDERS[args[1]])
        sys.exit()
    for name, cfg in PROVIDERS.items():
        if args and name not in args:
            continue
        if not args and name == "ollama" and not os.getenv("USE_OLLAMA"):
            continue
        call(name, cfg, PROMPT)