# app.py
import streamlit as st
from rag_chain import load_rag_chain
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

st.title("📚 RAG Chatbot (LCEL)")

# Load chain
rag_chain = load_rag_chain()

# Chat UI
user_input = st.chat_input("Ask a question about your PDFs...")

if user_input:
    response = rag_chain.invoke({"question": user_input})
    st.chat_message("user").write(user_input)
    st.chat_message("assistant").write(response.content)
