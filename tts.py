"""
tts.py  (Text-to-Speech)
-------------------------
Handles converting text into spoken audio and playing it out loud.

Phase 6 (Text-to-Speech) from the project spec.

NOTE: pyttsx3 has a known bug where calling engine.runAndWait() more than
once in the SAME running program can throw "run loop already started"
(this happens especially in Streamlit, which re-runs the script on every
button click). To completely avoid this, we run the text-to-speech in a
brand new, separate Python process every single time speak() is called.
That process starts fresh and exits fully afterward, so there is no
leftover state to cause errors.
"""

import subprocess
import sys
import tempfile
import os


def speak(text):
    """Prints the text and speaks it out loud (in a separate process)."""
    print("Assistant:", text)

    # Write the text to a temporary file so we don't have to worry about
    # quotes or special characters breaking the command.
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8') as f:
        f.write(text)
        temp_path = f.name

    # This small script runs in its own fresh Python process.
    script = (
        "import pyttsx3\n"
        f"with open(r'{temp_path}', 'r', encoding='utf-8') as f:\n"
        "    text = f.read()\n"
        "engine = pyttsx3.init()\n"
        "engine.setProperty('rate', 170)\n"
        "engine.setProperty('volume', 1.0)\n"
        "engine.say(text)\n"
        "engine.runAndWait()\n"
    )

    try:
        subprocess.run([sys.executable, "-c", script], timeout=30)
    except Exception as e:
        print("TTS Error:", e)
    finally:
        os.remove(temp_path)


# Quick test: run this file directly to test ONLY the text-to-speech part
if __name__ == "__main__":
    speak("Hello, I am your voice assistant. This is a test.")
    speak("This is a second sentence to prove it works multiple times in a row.")
