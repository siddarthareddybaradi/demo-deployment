import streamlit as st
from llm_client import get_llm_response
from prompts import build_prompt

st.set_page_config(page_title="LLM Demo Assistant", page_icon="🤖")

st.title("LLM Demo Assistant")

st.write("Ask any question and the AI assistant will respond.")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.chat_input("Ask a question")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    prompt = build_prompt(user_input)

    with st.spinner("Generating response..."):
        response = get_llm_response(prompt)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

for msg in st.session_state.messages:

    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])

    else:
        with st.chat_message("assistant"):
            st.write(msg["content"])


if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()