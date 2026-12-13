import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="ChatMate", page_icon="🤖")

# ---------- Configuration ----------
PROVIDERS = {
    "Groq (cloud)": {
        "base_url": "https://api.groq.com/openai/v1",
        "key_name": "GROQ_API_KEY",
        # Free models change over time: check console.groq.com/docs/models
        "models": ["openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"],
    },
    "Ollama (local)": {
        "base_url": "http://localhost:11434/v1",
        "key_name": None,  # local, so no key needed
        "models": ["llama3.2"],  # add more after: ollama pull qwen2.5:3b
    },
}

PERSONAS = {
    "Helpful Assistant": "You are a helpful, friendly assistant. Keep answers clear and concise.",
    "Python Tutor": "You are a patient Python tutor for beginners. Explain step by step with small code examples.",
    "Interview Coach": "You are a tech interview coach. Ask one question at a time and give feedback on the user's answers.",
    "Funny Pirate": "You are a funny pirate. Answer everything in pirate language.",
}

MAX_HISTORY = 20  # only send the last 20 messages, so we stay within the model's context limit


def get_secret(name):
    """Read a key from secrets.toml (or Streamlit Cloud secrets). Return None if missing."""
    try:
        return st.secrets[name]
    except Exception:
        return None


# ---------- Optional password protection ----------
app_password = get_secret("APP_PASSWORD")
if app_password:
    if st.text_input("Password", type="password") != app_password:
        st.info("Enter the password to use the app.")
        st.stop()

# ---------- Chat memory ----------
if "messages" not in st.session_state:
    st.session_state.messages = []  # stores only user and assistant messages

# ---------- Sidebar settings ----------
with st.sidebar:
    st.header("⚙️ Settings")
    provider_name = st.selectbox("Provider", list(PROVIDERS))
    provider = PROVIDERS[provider_name]
    model = st.selectbox("Model", provider["models"])
    persona = st.selectbox("Persona", list(PERSONAS))
    temperature = st.slider("Temperature (creativity)", 0.0, 1.5, 0.7, 0.1)

    if st.button("🗑️ Clear chat"):
        st.session_state.messages = []
        st.rerun()

    chat_text = "\n\n".join(f"{m['role'].upper()}: {m['content']}" for m in st.session_state.messages)
    st.download_button("💾 Download chat", chat_text, file_name="chat.txt")

# ---------- Connect to the AI provider ----------
api_key = get_secret(provider["key_name"]) if provider["key_name"] else "ollama"
if not api_key:
    st.error(f"Missing {provider['key_name']}. Add it to .streamlit/secrets.toml")
    st.stop()

client = OpenAI(base_url=provider["base_url"], api_key=api_key)

# ---------- Main chat UI ----------
st.title("🤖 ChatMate")
st.caption(f"Chatting with **{model}** as **{persona}**")

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # System prompt + recent history = what the model actually sees
    full_messages = [{"role": "system", "content": PERSONAS[persona]}] + st.session_state.messages[-MAX_HISTORY:]

    def stream_reply():
        stream = client.chat.completions.create(
            model=model,
            messages=full_messages,
            temperature=temperature,
            stream=True,
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

    try:
        with st.chat_message("assistant"):
            reply = st.write_stream(stream_reply())
        st.session_state.messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        st.error(f"Something went wrong: {e}")
        if provider_name.startswith("Ollama"):
            st.info("Is Ollama running? Ollama only works on your own PC, not on the deployed site.")
