import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# load env
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

PRIMARY_MODEL = "gemini-flash-lite-latest"
FALLBACK_MODEL = "gemini-flash-latest"

def generate_with_model(model_name, prompt):
    return client.models.generate_content(
        model=model_name,
        contents=prompt
    ).text

def ask_gemini(prompt: str) -> str:
    # retry primary
    for _ in range(2):
        try:
            return generate_with_model(PRIMARY_MODEL, prompt)
        except Exception:
            time.sleep(1)

    # fallback model
    try:
        return generate_with_model(FALLBACK_MODEL, prompt)
    except Exception:
        return "Model busy. Try again."
