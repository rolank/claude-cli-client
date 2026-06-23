# LLM Chat CLI

A simple command-line AI assistant built with Python.
This project uses the Anthropic Python SDK to send user prompts to an LLM and print the assistant's response in the terminal.

## Mini Project Summary

This mini project is a lightweight CLI chat client that:

* loads an API key from `.env`
* uses `anthropic` to call Claude
* uses `python-dotenv` to manage local environment variables
* prints model responses in an interactive terminal loop

## Project Overview

`llm-chat-cli` is a terminal-based chatbot. The user types a prompt, the program sends that prompt to Anthropic's API, and the assistant response is displayed in the terminal.

The project demonstrates:

* Reading user input from the terminal
* Loading environment variables from a `.env` file
* Using an API key securely
* Creating an Anthropic client
* Sending messages to an LLM
* Printing model responses
* Running a continuous chat loop until the user exits

## Project Structure

```text
llm-chat-cli/
├── main.py
├── pyproject.toml
├── .env
├── .gitignore
└── README.md
```

## Requirements

* Python 3.12 or newer
* `uv`
* Anthropic API key

## Installation

Install dependencies (already listed in `pyproject.toml`):

```bash
uv sync
```

Or add/install them manually:

```bash
uv add anthropic python-dotenv
```

## Environment Variables

Create a `.env` file in the project root:

```bash
touch .env
```

Add your Anthropic API key:

```env
LLM_API_KEY=your_api_key_here
```

Do not commit your `.env` file to GitHub.

Add this to `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
```

## Main Code

```python
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

LLM_API_KEY = os.environ["LLM_API_KEY"]
anthropic_client = Anthropic(api_key=LLM_API_KEY)

print("Welcome to your AI Assistant. Type 'goodbye' to quit.")

while True:
    prompt = input("You: ")

    if prompt.lower() == "goodbye":
        print("AI Assistant: Goodbye!")
        break

    message = anthropic_client.messages.create(
        max_tokens=1024,
        system="You are a helpful assistant.",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model="claude-sonnet-4-0",
    )

    for response in message.content:
        print(f"Assistant: {response.text}")
```

## Running the Project

Run the assistant:

```bash
uv run main.py
```

Example:

```text
Welcome to your AI Assistant. Type 'goodbye' to quit.
You: Explain MCP in simple terms.
Assistant: MCP stands for Model Context Protocol...
```

To exit:

```text
You: goodbye
AI Assistant: Goodbye!
```

## How It Works

The program starts by loading environment variables from the `.env` file:

```python
load_dotenv()
```

Then it reads the API key:

```python
LLM_API_KEY = os.environ["LLM_API_KEY"]
```

Next, it creates an Anthropic client:

```python
anthropic_client = Anthropic(api_key=LLM_API_KEY)
```

The program then enters an infinite loop:

```python
while True:
```

Inside the loop, it waits for user input:

```python
prompt = input("You: ")
```

If the user types `goodbye`, the program exits:

```python
if prompt.lower() == "goodbye":
    print("AI Assistant: Goodbye!")
    break
```

Otherwise, the prompt is sent to the LLM:

```python
message = anthropic_client.messages.create(...)
```

Finally, the assistant response is printed:

```python
for response in message.content:
    print(f"Assistant: {response.text}")
```

## Important Note

This basic version does not keep conversation history.

Each user message is sent independently to the model. That means the assistant does not remember previous messages unless conversation history is added manually.

## Possible Improvements

Future improvements could include:

* Add conversation memory
* Add better error handling
* Support multiple LLM providers
* Add streaming responses
* Save chat history to a file
* Connect the assistant to an MCP server
* Add commands such as `/help`, `/clear`, and `/exit`

## Example Future Direction

This project can later evolve into an MCP-powered AI assistant:

```text
CLI User
   ↓
LLM Chat CLI
   ↓
Anthropic API
   ↓
MCP Client
   ↓
MCP Server Tools, Resources, and Prompts
```

## License

This project is for learning purposes.
