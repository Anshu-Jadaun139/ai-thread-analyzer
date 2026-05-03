import openai
import json
import os
import sys

# Config file ko import karne ke liye path set karna
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GROQ_API_KEY, MODEL_NAME, BASE_URL

# Groq client setup (OpenAI library hi use karenge, bas URL change)
client = openai.OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL  # Ye line Groq ke liye zaroori hai
)

def analyze_thread(thread_text):
    prompt = f"""You are a cybersecurity threat analyst. Analyze this thread strictly.
Return ONLY a valid JSON object with these exact keys (no extra text, no markdown):
{{
  "threat_level": "low" | "medium" | "high",
  "category": "safe" | "phishing" | "malware" | "exploit" | "data_leak" | "scam",
  "iocs": ["IP", "domain", "hash", "URL"],
  "summary": "One line technical summary for SOC team."
}}

Thread: {thread_text}"""

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
            max_tokens=300
        )
        raw = response.choices[0].message.content.strip()
        # AI kabhi-kabhi ```json ... ``` add karta hai, usko clean karte hain
        raw = raw.replace("```json", "").replace("```", "").strip()
        return json.loads(raw)
    except Exception as e:
        return {"error": str(e), "threat_level": "unknown", "category": "error", "iocs": [], "summary": "AI failed to analyze"}