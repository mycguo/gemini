
import os
from google.genai import Client

client = Client(api_key=os.environ.get("GOOGLE_API_KEY"))

print("Listing models...")
try:
    for model in client.models.list():
        if "gemini" in model.name:
            print(f"Model: {model.name}")
            print(f"  Supported generation methods: {model.supported_generation_methods}")
except Exception as e:
    print(f"Error listing models: {e}")
