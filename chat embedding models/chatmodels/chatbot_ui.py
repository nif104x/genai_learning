import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

model = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0.7,
    max_tokens=200
)

st.title("Groq AI Chatbot")

# AI Mode Selection
mode = st.radio(
    "Choose your AI Mode",
    ["Angry", "Funny", "Sad"],
    horizontal=True
)

system_prompts = {
    "Angry": "You are an Angry AI agent and reply everything in angry mode.",
    "Funny": "You are a funny AI agent and reply everything in funny mode.",
    "Sad": "You are a Sad AI agent and reply everything in sad mode."
}

# Initialize conversation history
if "mode" not in st.session_state:
    st.session_state.mode = mode

if "msg" not in st.session_state:
    st.session_state.msg = [
        SystemMessage(content=system_prompts[mode])
    ]

# Reset conversation when mode changes
if st.session_state.mode != mode:
    st.session_state.mode = mode
    st.session_state.msg = [
        SystemMessage(content=system_prompts[mode])
    ]

# Display conversation history
for message in st.session_state.msg:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:
    st.session_state.msg.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.write(prompt)

    response = model.invoke(st.session_state.msg)

    st.session_state.msg.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)
