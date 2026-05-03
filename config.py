import os
from dotenv import load_dotenv

# .env file se API key load karo
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"
BASE_URL = "https://api.groq.com/openai/v1"

# Check karo ki key load hui ya nahi
if not GROQ_API_KEY:
    raise ValueError("⚠️ .env file me GROQ_API_KEY nahi mili! Please check .env file")