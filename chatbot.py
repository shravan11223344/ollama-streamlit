import os

from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

st.set_page_config(
    page_title="💬 chatbot",
    page_icon="🤖",
    layout="centered",
)
st.title(" Generative AI Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

llm = ChatGoogleGenerativeAI(
   model="gemini-3-flash-preview",
    temperature=0.7,
)

user_prompt = st.chat_input("ask Chatbot....")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user","content": user_prompt})

    
    message =[
        {"role":"system", "content": "You are a helpful assistant"},
        *st.session_state.chat_history
    ]

    response = llm.invoke(message)
    assistant_response = response.content[0]["text"].replace("\\n","\n")
    st.session_state.chat_history.append({"role":"assistant","content":assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)