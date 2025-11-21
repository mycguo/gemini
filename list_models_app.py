
import streamlit as st
import os
from google.genai import Client

st.title("List Models")

api_key = None
if "GOOGLE_API_KEY" in st.secrets:
    api_key = st.secrets["GOOGLE_API_KEY"]
elif "google_api_key" in st.secrets:
    api_key = st.secrets["google_api_key"]
elif "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]

if not api_key:
    st.error("API Key not found in secrets.")
else:
    try:
        client = Client(api_key=api_key)
        st.write("Listing models...")
        print("--- MODEL LIST START ---")
        for model in client.models.list():
            if "gemini" in model.name:
                st.write(f"Model: {model.name}")
                print(f"Model: {model.name}")
                st.write(f"Supported methods: {model.supported_generation_methods}")
        print("--- MODEL LIST END ---")
    except Exception as e:
        st.error(f"Error listing models: {e}")
