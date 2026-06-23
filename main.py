import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

LLM_API_KEY = os.getenv("LLM_API_KEY")

if not LLM_API_KEY:
    raise RuntimeError("Missing LLM_API_KEY environment variable.")

anthropic_client = Anthropic(api_key=LLM_API_KEY)

messages = []

print("Welcome to your AI Assistant. Type 'goodbye' to quit.")
print("-----------------------------------------------------\n")

while True:
    prompt = input("You: ")

    if prompt.strip().lower() == "goodbye":
        print("AI Assistant: Goodbye!")
        break

    messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    message = anthropic_client.messages.create(
        max_tokens=1024,
        system="You are a helpful assistant.",
        messages=messages,
        model="claude-sonnet-4-6",
    )

    assistant_text = ""

    for response in message.content:
        if hasattr(response, "text"):
            assistant_text += response.text

    print(f"Assistant: {assistant_text}")

    messages.append(
        {
            "role": "assistant",
            "content": assistant_text,
        }
    )
    print('----------------------------------------------------------------------\n\n')