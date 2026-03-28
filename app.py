import streamlit as st
import google.generativeai as genai

st.title("Borhan AI Pro 🚀")

# API Key from secrets
api_key = st.secrets["key"]
genai.configure(api_key=api_key)

# Simple logic to test connection
model = genai.GenerativeModel('gemini-1.5-flash')

if prompt := st.chat_input("Write something..."):
    st.chat_message("user").markdown(prompt)
    try:
        # সরাসরি জেনারেট করা
        response = model.generate_content(prompt)
        st.chat_message("assistant").markdown(response.text)
    except Exception as e:
        st.error(f"Error: {e}")
