# 🤖 ChatMate: Multi-Model AI Chatbot

A web chatbot that lets you switch between **cloud** (Groq) and **local** (Ollama) large language models, with personas, conversation memory and streaming responses.

🔗 **Live Demo:** _coming soon_

<!-- After deploying, add a screenshot: save it as assets/screenshot.png and uncomment the next line -->
<!-- ![ChatMate screenshot](assets/screenshot.png) -->

## ✨ Features
- 💬 **Conversation memory**: the bot remembers earlier messages in the chat
- 🔀 **Multiple providers**: Groq (cloud, fast) and Ollama (local, offline, private)
- 🧠 **Multiple models**: GPT-OSS 20B/120B and Qwen on Groq; Llama 3.2 on Ollama
- 🎭 **Personas** through system prompts: Helpful Assistant, Python Tutor, Interview Coach, Funny Pirate
- 🌡️ **Temperature control** to adjust how creative the answers are
- ⚡ **Streaming responses**: the answer appears word by word
- 💾 **Download chat** as a text file and 🗑️ **clear chat**
- 🔒 **Secure API keys** with Streamlit secrets, plus optional password protection

## 🛠️ Tech Stack
Python · Streamlit · OpenAI-compatible API client · Groq · Ollama

## 🏗️ How It Works
```
User ──► Streamlit UI ──► [system prompt + last 20 messages] ──► LLM (Groq or Ollama)
                ▲                                                      │
                └──────────────── streamed reply ◄─────────────────────┘
```
- LLMs are **stateless**, so the app keeps the chat history in `st.session_state` and resends it with every request.
- Only the **last 20 messages** are sent, to stay within the model's context window.
- Groq and Ollama both accept the **OpenAI API format**, so one client works with both by changing only `base_url`.

## 🚀 Run Locally
```bash
git clone https://github.com/suruchi810/genai-chatbot.git
cd genai-chatbot
python -m venv venv
venv\Scripts\activate          # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
```
Create `.streamlit/secrets.toml`:
```toml
GROQ_API_KEY = "your-groq-key"      # free at https://console.groq.com
# APP_PASSWORD = "optional-password"
```
Run:
```bash
streamlit run app.py
```
**Optional, local models:** install [Ollama](https://ollama.com) and run `ollama pull llama3.2`.

There is also `chat.py`, a minimal terminal version of the chatbot (about 30 lines), which shows the core idea.

## 📁 Project Structure
```
genai-chatbot/
├── app.py              # Streamlit web app
├── chat.py             # Minimal terminal chatbot (Ollama)
├── requirements.txt
└── .streamlit/
    └── secrets.toml    # API keys (not committed)
```

## 🧠 What I Learned
- How chat memory works with stateless LLMs
- System prompts and how they shape model behaviour
- Context window limits and trimming history
- The effect of temperature on responses
- Streaming responses for a better user experience
- Keeping API keys secret and out of version control

## 🐛 Challenges
- **Retired model names:** the Groq models I first used were removed by the provider, and the app returned 404 errors. I checked the API's live model list and updated the app.
- **Network timeouts:** a request to the API timed out, which taught me to use timeouts and retries for external API calls.
- **Secrets not loading:** the key was ignored because its line in `secrets.toml` was still commented out with `#`.

## 🔮 Future Improvements
- 🎤 Voice input with Whisper (speech to text)
- 📄 Upload PDFs and chat with them (RAG)
- 💾 Save chat history to a database
- ⚖️ "Compare models" mode: one question, two models side by side
