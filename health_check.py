# health_check.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ ERROR: No API Key found in .env")
else:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content("Respond with ONLY the word 'CONNECTED'")
        print(f"✅ GOOGLE API: {response.text.strip()}")
    except Exception as e:
        print(f"❌ GOOGLE API ERROR: {e}")