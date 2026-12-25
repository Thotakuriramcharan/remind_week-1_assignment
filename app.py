import os
import json
import streamlit as st
from zoneinfo import ZoneInfo
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from google import genai

st.set_page_config(page_title="Re-Mind", page_icon="📚")

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")
API_KEY = os.getenv("GEMINI_API_KEY")
DATA_FILE = Path(__file__).with_name("chat_history.json")
IST = ZoneInfo("Asia/Kolkata")
if not API_KEY:
    st.error("Gemini API key is missing.")
    st.stop()

client = genai.Client(api_key=API_KEY)


def load_history():
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        st.error("Chat history is corrupted.")
        st.stop()


def save_history(history):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(history, f, indent=4, ensure_ascii=False)


def save_interaction(query, response):
    history = load_history()

    history.append({
        "query": query,
        "response": response,
        "time": datetime.now(IST).isoformat()
    })

    save_history(history)

st.title("📚 Re-Mind")
st.caption("Your personal AI study companion")

if "messages" not in st.session_state:
    st.session_state.messages = []

    for item in load_history():
        st.session_state.messages.append({
            "role": "user",
            "content": item["query"]
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": item["response"]
        })

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if query := st.chat_input("Ask a question..."):
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    try:
        with st.spinner("Thinking..."):
            result = client.models.generate_content(
                model=MODEL,
                contents=query
            )

        reply = result.text

    except Exception:
        st.error("Unable to generate a response. Please try again.")
        st.stop()

    if not reply:
        st.error("No response received.")
        st.stop()

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.markdown(reply)

    save_interaction(query, reply)
with st.sidebar:
    st.header("Chat History")

    history = load_history()
    today = datetime.now(IST).date()

    count = sum(
        1 for item in history
        if datetime.fromisoformat(item["time"]).date() == today
    )

    st.metric("Questions asked today", count)

    st.divider()
    st.subheader("Recent questions")

    if not history:
        st.caption("No conversations yet.")

    for item in reversed(history[-10:]):
        timestamp = datetime.fromisoformat(item["time"])

        with st.expander(item["query"]):
            st.markdown(item["response"])
            st.caption(timestamp.strftime("%d %b %Y, %I:%M %p"))

    st.divider()

    if st.button("Clear history"):
        save_history([])
        st.session_state.messages = []
        st.rerun()