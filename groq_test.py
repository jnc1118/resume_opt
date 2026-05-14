import os
import httpx
from dotenv import load_dotenv

load_dotenv("c:\\smart_resume\\.env")
api_key = os.environ.get("GROQ_API_KEY")

prompt = "A" * 100000

resp = httpx.post(
    "https://api.groq.com/openai/v1/chat/completions",
    headers={"Authorization": f"Bearer {api_key}"},
    json={"model": "llama-3.1-8b-instant", "messages": [{"role": "user", "content": prompt}]}
)
print("Status:", resp.status_code)
print(resp.text[:200])
