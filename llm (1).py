"""
llm.py  (LLM API Integration)
------------------------------
Sends the user's text to Groq's free LLM API and returns the reply.

Groq uses the SAME format as OpenAI's library, just with a different
base_url and API key -- so we reuse the "openai" package but point it
at Groq's servers instead.

Phase 5 (LLM API Integration) from the project spec.
"""

from openai import OpenAI
from config import GROQ_API_KEY

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = "You are a friendly voice assistant. Keep replies short and conversational, ideally under 3 sentences."


def ask_llm(user_text):
    """
    Sends user_text to the LLM and returns its reply as a string.
    Returns a friendly error message if the API call fails.
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",   # fast, free Groq model
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print("API Error:", e)
        return "Sorry, I ran into a problem contacting the AI service."


# Quick test: run this file directly to test ONLY the LLM part
if __name__ == "__main__":
    reply = ask_llm("What is the capital of France?")
    print("AI reply:", reply)
