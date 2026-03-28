import streamlit as st
import google.generativeai as genai

st.title("Borhan AI Pro 🚀")

# API Key from secrets
if "key" in st.secrets:
    genai.configure(api_key=st.secrets["key"])
else:
    st.error("API Key not found!")
    st.stop()

# Forcefully selecting the correct model path
@st.cache_resource
def get_model():
    # Adding 'models/' prefix is the secret trick
    return genai.GenerativeModel('models/gemini-1.5-flash')

model = get_model()

if prompt := st.chat_input("Write something..."):
    st.chat_message("user").markdown(prompt)
    try:
        # Directly generating content
        response = model.generate_content(prompt)
        st.chat_message("assistant").markdown(response.text)
    except Exception as e:
        # If Flash fails, we try Pro as a backup automatically
        st.warning("Trying backup model...")
        try:
            backup_model = genai.GenerativeModel('models/gemini-1.5-pro')
            response = backup_model.generate_content(prompt)
            st.chat_message("assistant").markdown(response.text)
        except Exception as e2:
            st.error(f"Final Error: {e2}")
