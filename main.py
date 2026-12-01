import os
import requests
from dotenv import load_dotenv

# Load configuration from .env
load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL")
BASE_URL = os.getenv("OLLAMA_BASE_URL")

if not MODEL or not BASE_URL:
    raise SystemExit(
        "Configuration missing. Set OLLAMA_MODEL and OLLAMA_BASE_URL in your .env file."
    )

SYSTEM_PROMPT = """
You are a helpful AI learning assistant.
- Explain concepts in simple, clear language.
- Use beginner-friendly examples.
- Break complex topics into smaller steps.
- Do not invent facts.
- If you are unsure, clearly say so.
"""

API_URL = f"{BASE_URL.rstrip('/')}/api/chat"

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("=" * 45)
print("       Welcome to Python AI Assistant")
print("=" * 45)
print(f"Model: {MODEL}")
print("Type 'exit' or 'quit' to close.")
print("Type 'clear' to reset the conversation.\n")

while True:
    try:
        user_input = input("You: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nAssistant: Goodbye!")
        break

    if user_input.lower() in {"exit", "quit"}:
        print("\nAssistant: Goodbye! Have a nice day.")
        break

    if user_input.lower() == "clear":
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        print("Assistant: Conversation cleared.\n")
        continue

    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    try:
        response = requests.post(
            API_URL,
            json={
                "model": MODEL,
                "messages": messages,
                "stream": False,
            },
            timeout=180,
        )
        response.raise_for_status()
        data = response.json()

        answer = data["message"]["content"]
        messages.append({"role": "assistant", "content": answer})

        print(f"\nAssistant: {answer}\n")
        print(f"Model: {data.get('model', MODEL)}")

        prompt_tokens = data.get("prompt_eval_count")
        completion_tokens = data.get("eval_count")

        if prompt_tokens is not None and completion_tokens is not None:
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Completion tokens: {completion_tokens}")
            print(f"Total tokens: {prompt_tokens + completion_tokens}")
        else:
            print("Token usage: Not provided by Ollama.")

        print("-" * 45)

    except requests.exceptions.ConnectionError:
        # Remove the unanswered user message so history stays consistent.
        messages.pop()
        print("\nError: Cannot connect to Ollama. Make sure Ollama is running.\n")

    except requests.exceptions.Timeout:
        messages.pop()
        print("\nError: The request timed out. Please try again.\n")

    except requests.exceptions.HTTPError as error:
        messages.pop()
        status = error.response.status_code if error.response is not None else None

        if status == 404:
            print(f"\nError: Model '{MODEL}' was not found. Run: ollama pull {MODEL}\n")
        elif status == 429:
            print("\nError: Ollama is busy or rate-limited. Try again shortly.\n")
        else:
            print(f"\nOllama HTTP error: {error}\n")

    except (KeyError, ValueError) as error:
        messages.pop()
        print(f"\nError: Could not understand Ollama's response: {error}\n")

    except requests.exceptions.RequestException as error:
        messages.pop()
        print(f"\nRequest error: {error}\n")

    except Exception as error:
        messages.pop()
        print(f"\nUnexpected error: {error}\n")
