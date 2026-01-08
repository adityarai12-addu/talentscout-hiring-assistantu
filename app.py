import streamlit as st
import ollama

from prompts import get_system_prompt
from utils import is_exit_keyword

# ---------------- Page Config ----------------
st.set_page_config(page_title="TalentScout Hiring Assistant")
st.title("🤖 TalentScout Hiring Assistant")

# ---------------- Conversation Memory ----------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": get_system_prompt()}
    ]

# ---------------- Auto Greeting (First Load) ----------------
if len(st.session_state.messages) == 1:
    try:
        response = ollama.chat(
            model="mistral",
            messages=st.session_state.messages
        )
        st.session_state.messages.append({
            "role": "assistant",
            "content": response["message"]["content"]
        })
    except Exception:
        st.session_state.messages.append({
            "role": "assistant",
            "content": "⚠️ Local LLM not responding. Please ensure Ollama is running."
        })

# ---------------- User Input ----------------
user_input = st.chat_input("Type your response...")

if user_input:

    # Exit handling
    if is_exit_keyword(user_input):
        st.chat_message("assistant").write(
            "Thank you for your time! Our recruitment team will contact you soon."
        )
        st.stop()

    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Call Local LLM (Ollama)
    try:
        response = ollama.chat(
            model="mistral",
            messages=st.session_state.messages
        )
        assistant_reply = response["message"]["content"]

    except Exception:
        assistant_reply = (
            "⚠️ Local LLM service is temporarily unavailable.\n\n"
            "Please make sure `ollama serve` is running."
        )

    # Save assistant reply
    st.session_state.messages.append(
        {"role": "assistant", "content": assistant_reply}
    )

# ---------------- Display Chat History ----------------
for msg in st.session_state.messages[1:]:
    st.chat_message(msg["role"]).write(msg["content"])
