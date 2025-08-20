import streamlit as st
import requests

st.set_page_config(page_title="RAG Chatbot", page_icon="🤖")

st.title("🤖 RAG Chatbot")
st.write("Backend ilə əlaqə qurmaq üçün sadə interfeys.")

# Docker Compose və lokal run üçün universal backend URL
# Lokalda test edirsənsə "http://127.0.0.1:8000"
# Docker Compose-da "http://backend:8000"
BACKEND_URL = "http://backend:8000"  # Docker Compose üçün
#BACKEND_URL = "http://127.0.0.1:8000"  # Lokal test üçün

user_input = st.text_input("Mesajınızı yazın:")

if st.button("Göndər"):
    if user_input.strip() != "":
        try:
            response = requests.post(
                f"{BACKEND_URL}/chat", 
                json={"text": user_input}
            )
            if response.status_code == 200:
                st.success(f"Chatbot cavabı: {response.json()['reply']}")
            else:
                st.error("Backend cavab vermədi ❌")
        except Exception as e:
            st.error(f"Xəta: {e}")
    else:
        st.warning("Zəhmət olmasa mesaj yazın.")
