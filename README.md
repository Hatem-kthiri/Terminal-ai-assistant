# Python Terminal AI Assistant (Ollama)

A beginner-friendly terminal chatbot built with Python and a locally running Ollama model. This project is configured for `llama3.2:3b`.

## Features

- Runs locally through Ollama; no cloud API key is required.
- Loads model and server settings from `.env` with `python-dotenv`.
- Uses a system prompt to guide the assistant's responses.
- Keeps conversation history during the session.
- Supports `exit`, `quit`, and `clear` commands.
- Displays model name and token usage when Ollama provides it.
- Handles connection, timeout, HTTP, and unexpected errors.

## Requirements

- Python 3.9 or newer
- Ollama installed and running
- The `llama3.2:3b` model downloaded

Check that the model is available:

```bash
ollama list
```

If needed, download it:

```bash
ollama pull llama3.2:3b
```

## Setup

1. Open a terminal in this project folder.
2. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Check `.env`. It should contain:

   ```env
   OLLAMA_MODEL=llama3.2:3b
   OLLAMA_BASE_URL=http://localhost:11434
   ```

   `.env.example` is provided as a template. Copy it to `.env` if needed.

## Run

Make sure Ollama is running, then execute:

```bash
python main.py
```

Type a question and press Enter. Use `clear` to start a fresh conversation or `exit` / `quit` to close the assistant.

## Example interaction

```text
Welcome to Python AI Assistant
Model: llama3.2:3b
Type 'exit' or 'quit' to close.
Type 'clear' to reset the conversation.

You: What is Python?

Assistant: Python is a programming language known for its readable syntax.
It is commonly used for web development, automation, data analysis, and AI.

Model: llama3.2:3b
Prompt tokens: 35
Completion tokens: 30
Total tokens: 65

You: exit
Assistant: Goodbye! Have a nice day.
```

*The answer and token counts above are illustrative; actual output depends on your prompt and model response.*

## Project structure

```text
terminal-ai-assistant/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

## Security and Git

- `.env` is ignored by Git.
- Do not commit secrets or private configuration.
- This project does not require an API key; `.env` stores local Ollama configuration.

## How it works

Python sends the conversation to Ollama's local `/api/chat` endpoint using an HTTP POST request. Ollama runs `llama3.2:3b` and returns the assistant response and, when available, token usage statistics.
