import os
from dotenv import load_dotenv
from pathlib import Path
import google.generativeai as genai

# Load .env file safely
env_path = Path(__file__).with_name("api.env")
load_dotenv(env_path)

def initialize():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables.")
    genai.configure(api_key=api_key)

def get_gemini_response(prompt):
    initialize()

    try:
        # Correct model for your SDK
        model = genai.GenerativeModel("gemini-flash-latest")

        # Correct method for your SDK
        response = model.generate_content(
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"ERROR: {e}"

if __name__ == "__main__":
    print(get_gemini_response("Hello from JARRY!"))
