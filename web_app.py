
"""
web_app.py  (Web Interface using Streamlit) — Upgraded UI
-----------------------------------------------------------
Same voice assistant logic as before (stt -> text_utils -> llm -> tts),
just with a nicer, chat-style interface.
 
HOW TO RUN:
  1. pip install -r requirements.txt
  2. streamlit run web_app.py
  3. Your browser will open automatically with the app.
 
NOTE: The microphone is accessed on the machine running this script.
This works great when you run it locally (streamlit run web_app.py on
your own laptop). It will NOT work if you deploy this to a cloud
server (like Streamlit Community Cloud), because there is no physical
microphone there.
"""
 
import streamlit as st
from stt import listen_and_transcribe
from text_utils import clean_text
from llm import ask_llm
from tts import speak
 
# ---------------------------------------
# PAGE SETUP
# ---------------------------------------
st.set_page_config(
    page_title="AI Voice Assistant",
    page_icon="🎙️",
    layout="centered",
)
 
# ---------------------------------------
# CUSTOM STYLING
# ---------------------------------------
st.markdown("""
<style>
    .main {
        background-color: #0f1117;
    }
    .title-container {
        text-align: center;
        padding: 1.5rem 0 0.5rem 0;
    }
    .title-container h1 {
        font-size: 2.4rem;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        text-align: center;
        color: #9ca3af;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }
    .mic-button-wrap {
        display: flex;
        justify-content: center;
        margin-bottom: 1.5rem;
    }
    div.stButton > button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.9rem 2.2rem;
        font-size: 1.1rem;
        font-weight: 600;
        box-shadow: 0 4px 14px rgba(99, 102, 241, 0.4);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 18px rgba(99, 102, 241, 0.55);
        color: white;
    }
    .chat-bubble-user {
        background-color: #2563eb;
        color: white;
        padding: 0.75rem 1.1rem;
        border-radius: 18px 18px 4px 18px;
        max-width: 80%;
        margin: 0.4rem 0 0.4rem auto;
        text-align: right;
        font-size: 0.98rem;
    }
    .chat-bubble-assistant {
        background-color: #1f2430;
        color: #e5e7eb;
        padding: 0.75rem 1.1rem;
        border-radius: 18px 18px 18px 4px;
        max-width: 80%;
        margin: 0.4rem auto 0.4rem 0;
        text-align: left;
        font-size: 0.98rem;
    }
    .chat-row {
        display: flex;
        flex-direction: column;
    }
    .empty-state {
        text-align: center;
        color: #6b7280;
        padding: 2rem 0;
        font-size: 0.95rem;
    }
</style>
""", unsafe_allow_html=True)
 
# ---------------------------------------
# HEADER
# ---------------------------------------
st.markdown("""
<div class="title-container">
    <h1>🎙️ AI Voice Assistant</h1>
</div>
<p class="subtitle">Tap the button, speak naturally, and get an instant spoken reply.</p>
""", unsafe_allow_html=True)
 
# ---------------------------------------
# SESSION STATE
# ---------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []
 
# ---------------------------------------
# MIC BUTTON
# ---------------------------------------
st.markdown('<div class="mic-button-wrap">', unsafe_allow_html=True)
listen_clicked = st.button("🎤  Start Listening")
st.markdown('</div>', unsafe_allow_html=True)
 
status_placeholder = st.empty()
 
if listen_clicked:
    status_placeholder.info("🎧 Get ready... microphone is starting up.")
 
    with st.spinner("🔴 Listening now — speak clearly!"):
        raw_text = listen_and_transcribe()
        user_text = clean_text(raw_text)
 
    status_placeholder.empty()
 
    if not user_text:
        st.warning("Sorry, I couldn't understand that. Try speaking closer to the mic, right after the spinner appears.")
    else:
        with st.spinner("💭 Thinking..."):
            reply = ask_llm(user_text)
 
        # Speak the reply out loud (through your computer's speakers)
        speak(reply)
 
        # Save this exchange to show on the page
        st.session_state.history.append({"user": user_text, "assistant": reply})
        st.rerun()
 
# ---------------------------------------
# CONVERSATION DISPLAY (chat-bubble style)
# ---------------------------------------
st.divider()
 
if not st.session_state.history:
    st.markdown('<div class="empty-state">No conversation yet. Click "🎤 Start Listening" above to begin.</div>', unsafe_allow_html=True)
else:
    # Optional: clear button
    col1, col2 = st.columns([4, 1])
    with col2:
        if st.button("🗑️ Clear"):
            st.session_state.history = []
            st.rerun()
 
    for turn in st.session_state.history:
        st.markdown(f'<div class="chat-row"><div class="chat-bubble-user">🧑 {turn["user"]}</div></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="chat-row"><div class="chat-bubble-assistant">🤖 {turn["assistant"]}</div></div>', unsafe_allow_html=True)