"""Step 1: the simplest possible chatbot, in the terminal.

Run:  python chat.py   (Ollama must be running with llama3.2 downloaded)
"""
from openai import OpenAI

# Ollama understands the OpenAI format, so we point the client at it.
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODEL = "llama3.2"

# The conversation history. LLMs remember nothing by themselves,
# so we send this whole list with every request.
messages = [
    {"role": "system", "content": "You are a helpful and friendly assistant."}
]

print("Chatbot ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    print("Bot: ", end="", flush=True)
    reply = ""
    # stream=True gives the answer piece by piece, like ChatGPT does
    stream = client.chat.completions.create(model=MODEL, messages=messages, stream=True)
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            text = chunk.choices[0].delta.content
            print(text, end="", flush=True)
            reply += text
    print("\n")

    messages.append({"role": "assistant", "content": reply})
