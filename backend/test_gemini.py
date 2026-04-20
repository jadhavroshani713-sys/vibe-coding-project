import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
print(f"Testing with API key: {api_key[:10]}...")

try:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-flash-latest")
    response = model.generate_content("Say 'Hello, VenueX!'")
    print("\n[SUCCESS] Gemini Response:")
    print(response.text)
except Exception as e:
    print("\n[FAILURE] Error connecting to Gemini:")
    print(e)
