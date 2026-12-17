"""
config.py
---------
Loads the Groq API key securely from the .env file.

Requires: pip install python-dotenv
Get a free Groq API key at: https://console.groq.com  (API Keys section)
"""

import os
from dotenv import load_dotenv

load_dotenv()   # reads the .env file and loads its values

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Check your .env file has: GROQ_API_KEY=your_key_here")
