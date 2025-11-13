import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load .env file from current directory
load_dotenv()

# Check if key is available
api_key = os.getenv("GOOGLE_GEMINI_KEY")

if not api_key:
    print("❌ GOOGLE_GEMINI_KEY not found! Make sure .env file exists and has the key.")
    exit()

# Configure Gemini
genai.configure(api_key=api_key)

# Try listing models
try:
    models = genai.list_models()
    print("\n✅ === Available Gemini Models ===\n")
    for model in models:
        print(model.name)
except Exception as e:
    print("❌ Error:", e)
