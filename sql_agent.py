import os
import json
import psycopg
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

def run_sql(query):
    if not query.strip().lower().startswith("select"):   # safety check
        return "Error: only SELECT queries are allowed."
    with psycopg.connect(os.getenv("DATABASE_URL")) as conn:
        rows = conn.execute(query).fetchall()
    return str(rows)


tools = [{
    "type": "function",
    "function": {
        "name": "run_sql",
        "description": "Run a read-only SQL SELECT query on the Postgres database",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "A SQL SELECT query"}
            },
            "required": ["query"],
        },
    },
}]

SYSTEM = """You answer questions using a Postgres database.
Table: orders(id, customer TEXT, product TEXT, amount NUMERIC, order_date DATE)
Use the run_sql tool to get data. Answer in 1-2 sentences."""

def ask(question):
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": question},
    ]
    # Trip 1: AI decides what SQL to run
    resp = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"), messages=messages, tools=tools)
    ai_msg = resp.choices[0].message

    if not ai_msg.tool_calls:                 # answered directly
        return ai_msg.content

    call = ai_msg.tool_calls[0]
    query = json.loads(call.function.arguments)["query"]
    print("  SQL:", query)                    # show the SQL the AI wrote
    result = run_sql(query)
    print("  Result:", result)

    messages.append(ai_msg)
    messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    # Trip 2: AI explains the result
    final = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"), messages=messages, tools=tools)
    return final.choices[0].message.content


while True:
    q = input("\nAsk: ")
    if q == "quit":
        break
    print("Answer:", ask(q))