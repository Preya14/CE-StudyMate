
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )

if not MODEL:
    raise ValueError(
        "GEMINI_MODEL is missing. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)
