
import os
import hashlib
from io import BytesIO

import streamlit as st
from groq import Groq
from gtts import gTTS
from dotenv import load_dotenv
import streamlit as st

st.write("Checking Streamlit Secrets...")

st.write(
    "GROQ_API_KEY exists:",
    "GROQ_API_KEY" in st.secrets
)

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

load_dotenv()

st.set_page_config(
    page_title="Wale AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODEL = "openai/gpt-oss-120b"
TRANSCRIPTION_MODEL = "whisper-large-v3"

SYSTEM_PROMPT = """
You are a helpful, intelligent AI assistant.
You can answer questions about Artificial Intelligence,
Machine Learning, Deep Learning, Python, Data Science,
programming, technology, education and general topics.

Give clear, accurate and beginner-friendly answers.
Use examples when helpful.
Respond in the same language as the user.
If the user writes in Urdu or Roman Urdu, respond accordingly.
"""

# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #f1f5f9;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #e2e8f0;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
}

[data-testid="stSidebar"] {
    background: #111827;
}

.stChatMessage {
    background: #172033;
    border: 1px solid #263449;
    border-radius: 14px;
}

.stChatInput textarea {
    background: #172033;
    color: white;
}

div.stButton > button {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_audio" not in st.session_state:
    st.session_state.processed_audio = None

if "voice_enabled" not in st.session_state:
    st.session_state.voice_enabled = True


# --------------------------------------------------
# GROQ CLIENT
# --------------------------------------------------

import os
import streamlit as st
from groq import Groq

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("API key missing. Please check Streamlit Cloud Secrets.")
    st.stop()

client = Groq(api_key=api_key)



# --------------------------------------------------
# AI RESPONSE
# --------------------------------------------------

def ask_ai(user_message):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    messages.extend([
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages
        if m["role"] in ("user", "assistant")
    ])

    messages.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.6,
        max_completion_tokens=2000
    )

    return response.choices[0].message.content


# --------------------------------------------------
# SPEECH TRANSCRIPTION
# --------------------------------------------------

def transcribe_audio(audio_bytes):

    transcription = client.audio.transcriptions.create(
        file=("recording.wav", audio_bytes),
        model=TRANSCRIPTION_MODEL
    )

    return transcription.text.strip()


# --------------------------------------------------
# TEXT TO SPEECH
# --------------------------------------------------

def generate_speech(text):

    # Urdu script uses Urdu speech.
    # Otherwise use English speech.
    language = "ur" if any(
        "\u0600" <= char <= "\u06FF" for char in text
    ) else "en"

    audio_buffer = BytesIO()

    tts = gTTS(text=text, lang=language)
    tts.write_to_fp(audio_buffer)

    audio_buffer.seek(0)
    return audio_buffer.read()


# --------------------------------------------------
# PROCESS USER MESSAGE
# --------------------------------------------------

def process_message(user_message):

    if not user_message.strip():
        return

    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        with st.spinner("AI is thinking..."):

            answer = ask_ai(user_message)

            audio_data = None

            if st.session_state.voice_enabled:
                try:
                    audio_data = generate_speech(answer)
                except Exception:
                    audio_data = None

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "audio": audio_data
        })

    except Exception as error:

        st.session_state.messages.append({
            "role": "assistant",
            "content": f"Sorry, an error occurred: {error}",
            "audio": None
        })


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 🤖 Wale AI")

    st.caption("Your Personal AI Assistant")

    st.divider()

    if st.button("＋ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.processed_audio = None
        st.rerun()

    if st.button("🗑 Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.processed_audio = None
        st.rerun()

    st.divider()

    st.markdown("### ⚙️ Settings")

    st.session_state.voice_enabled = st.toggle(
        "Voice Responses",
        value=st.session_state.voice_enabled
    )

    st.markdown("### 🧠 AI Model")
    st.code(MODEL)

    st.divider()

    st.markdown("### 📊 Conversation")
    st.write(f"Messages: {len(st.session_state.messages)}")

    st.caption("Powered by Groq AI")


# --------------------------------------------------
# MAIN DASHBOARD
# --------------------------------------------------

st.markdown(
    '<div class="main-title">🤖 Wale AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask anything. Learn AI, ML, Python and more.</div>',
    unsafe_allow_html=True
)

st.write("")

# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("audio"):
            st.audio(
                message["audio"],
                format="audio/mp3"
            )


# --------------------------------------------------
# TEXT INPUT
# --------------------------------------------------

user_input = st.chat_input("Ask me anything...")

if user_input:
    process_message(user_input)
    st.rerun()


# --------------------------------------------------
# MICROPHONE INPUT
# --------------------------------------------------

st.divider()

st.markdown("### 🎙️ Ask using your voice")

audio_file = st.audio_input(
    "Record your question",
    key="voice_recorder"
)

if audio_file:

    audio_bytes = audio_file.getvalue()
    audio_hash = hashlib.md5(audio_bytes).hexdigest()

    if audio_hash != st.session_state.processed_audio:

        st.session_state.processed_audio = audio_hash

        try:
            with st.spinner("Converting your speech to text..."):
                spoken_text = transcribe_audio(audio_bytes)

            if spoken_text:
                st.success(f"You said: {spoken_text}")
                process_message(spoken_text)
                st.rerun()
            else:
                st.warning("I could not understand your voice. Please try again.")

        except Exception as error:
            st.error(f"Speech recognition error: {error}")
