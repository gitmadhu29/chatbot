import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load the API key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Set up the web page
st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")
st.title("🤖 My AI Chatbot")

# Initialize chat history in the browser
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful, friendly assistant."}
    ]

# Display existing chat history
for msg in st.session_state.messages[1:]:  # Skip the system message
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box at the bottom
if prompt := st.chat_input("Say something..."):
    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get AI response
    chat_completion = client.chat.completions.create(
        messages=st.session_state.messages,
        model="llama-3.1-8b-instant",
    )
    reply = chat_completion.choices[0].message.content

    # Show AI response
    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
