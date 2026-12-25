import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

load_dotenv()
st.set_page_config(page_title="My Personal AI Assistant", page_icon="🤖")
st.title("🤖 My Personal AI Assistant")
st.caption("Learn • Plan • Build • Transform")

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
if not api_key:
    st.error("Configure OPENAI_API_KEY in your .env file.")
    st.stop()
client = OpenAI(api_key=api_key)

instructions = """You are a friendly personal AI assistant.
Help users learn, plan their day and draft professional messages.
Explain concepts in simple language and give practical steps.
Ask for clarification when needed. Be honest about uncertainty.
Do not claim to perform external actions."""

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Personalize Your Assistant")
    name = st.text_input("First name (optional)")
    goal = st.text_input("Learning goal (optional)")
    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("How can I help you today?")
if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    history = st.session_state.messages + [
        {"role": "user", "content": prompt}
    ]
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.responses.create(
                    model=model,
                    instructions=(instructions
                        + f"\nUser name: {name or 'Learner'}"
                        + f"\nLearning goal: {goal or 'Not specified'}"),
                    input=history[-12:],
                    max_output_tokens=800,
                    store=False
                )
                answer = response.output_text
                if answer:
                    st.markdown(answer)
                    st.session_state.messages.extend([
                        {"role": "user", "content": prompt},
                        {"role": "assistant", "content": answer}
                    ])
                else:
                    st.warning("No text response received. Try again.")
            except OpenAIError:
                st.error("Request failed. Check API key, model, billing and connection.")
