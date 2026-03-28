import streamlit as st
import google.generativeai as genai

# Set browser tab title and icon
st.set_page_config(page_title="Borhan's First AI", page_icon="🤖")

# Main heading of your chatbot
st.title("Borhan's First AI 🚀")
st.caption("I am ready to answer any of your questions!")

# Configure Gemini with the API Key from Streamlit secrets
try:
    genai.configure(api_key=st.secrets["key"])
except KeyError:
    st.error("API Key not found! Please check Streamlit Secrets.")
    st.stop()

# Initialize the Generative AI model
model = genai.GenerativeModel('gemini-1.5-flash')

# Create a session state to save chat history
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# Display previous chat history on the screen
for message in st.session_state.chat_session.history:
    role = "assistant" if message.role == "model" else "user"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Input box for the user to type messages
user_input = st.chat_input("Type your message here...")

if user_input:
    # Display the user's message
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Generate the AI's response and display it
    with st.chat_message("assistant"):
        try:
            response = st.session_state.chat_session.send_message(user_input)
            st.markdown(response.text)
        except Exception as e:
            st.error(f"Sorry, an error occurred: {e}")