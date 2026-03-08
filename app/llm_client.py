import streamlit as st
from langchain_groq import ChatGroq


def get_llm():

    groq_api_key = st.secrets["GROQ_API_KEY"]

    llm = ChatGroq(
        api_key=groq_api_key,
        model="llama-3.1-8b-instant",
        temperature=0.3,
    )

    return llm


def get_llm_response(prompt: str):

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content