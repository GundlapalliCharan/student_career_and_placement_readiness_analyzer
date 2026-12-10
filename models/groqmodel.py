import streamlit as st
from langchain_groq import ChatGroq

api_key = st.secrets["API_KEY"]
model = ChatGroq(api_key=api_key, model="openai/gpt-oss-120b", temperature=0.3,max_tokens=1024)