import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
)

# 1. The real function: our code runs this (fake data for now)
def get_weather(city):
    return f"75°F and sunny in {city}"

def get_time(city):
    return f"It is 3:00 PM in {city}"   # fake for now

# 2. The description: what the AI reads
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"}
            },
            "required": ["city"],
        },
    },
},{
    "type": "function",
    "function": {
        "name": "get_time",
        "description": "Get the current local time in a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"}
            },
            "required": ["city"],
        },
    },
},]

available = {
    "get_weather": get_weather,
    "get_time": get_time,
}

# Trip 1: send the question + the tool description
messages = [
    {"role": "system", "content": "You are a helpful assistant. Answer in 2-3 sentences."},
    {"role": "user", "content": "What is Kafka?"},
]

resp = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=messages,
    tools=tools,           # ← tell the AI which functions exist
)

ai_msg = resp.choices[0].message

if not ai_msg.tool_calls:          # no tool requested?
    print("Direct answer:", ai_msg.content)
    exit()                         # stop here, we're done

# Our code runs the function the AI asked for
call = ai_msg.tool_calls[0]
args = json.loads(call.function.arguments)   # text → dictionary
func = available[call.function.name]   # look up the function by its name
result = func(args["city"])            # run it
print("Function result:", result)

# Add the AI's request + our result to the conversation
messages.append(ai_msg)
messages.append({
    "role": "tool",
    "tool_call_id": call.id,     # the ticket number
    "content": result,
})

# Trip 2: the AI writes the final answer
final = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=messages,
    tools=tools,
)
print("Final answer:", final.choices[0].message.content)