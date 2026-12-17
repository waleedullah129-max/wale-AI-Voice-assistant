"""
stt.py  (Speech-to-Text)
------------------------
Handles: listening through the microphone, and converting
recorded speech into written text.

Phase 2 (Audio Input) + Phase 3 (Speech-to-Text) from the project spec.
"""

import speech_recognition as sr

recognizer = sr.Recognizer()


def listen_and_transcribe():
    """
    Records audio from the microphone and converts it to text.
    Returns an empty string "" if nothing was understood.
    """
    with sr.Microphone() as source:
        print("\nListening... (speak now)")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)  # reduces background noise
        try:
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=12)
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return ""

    try:
        text = recognizer.recognize_google(audio)   # free Google speech-to-text service
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Sorry, I couldn't understand that.")
        return ""
    except sr.RequestError:
        print("Speech service unavailable — check your internet connection.")
        return ""


# Quick test: run this file directly to test ONLY the microphone + STT part
if __name__ == "__main__":
    result = listen_and_transcribe()
    print("Final result:", result)
