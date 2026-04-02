from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    print("✅ Ready! API Key loaded.")
else:
    print("❌ API Key not found. Check your .env file.")
