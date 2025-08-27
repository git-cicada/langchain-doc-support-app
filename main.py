"""This holds STREAMLIT UI code"""
from typing import Set
import streamlit as st
from backend.core import run_llm

st.header("LangChainDoc - AI Powered Documentation Helper Bot")

prompt = st.text_input("Prompt", placeholder="Enter your prompt here..")

# Initialize session state
if "chat_answers_history" not in st.session_state:
    st.session_state["chat_answers_history"] = []
    st.session_state["user_prompt_history"] = []
    st.session_state["chat_history"] = []

def create_sources_string(source_urls: Set[str]) -> str:
    if not source_urls:
        return ""
    sources_list = list(source_urls)
    sources_list.sort()
    sources_string = "sources:\n"
    for i, source in enumerate(sources_list):
        sources_string += f"- {source}\n"
    return sources_string

if prompt:
    with st.spinner("Generating response.."):
        generated_response = run_llm(
            query=prompt, chat_history=st.session_state["chat_history"]
        )

        formatted_response = generated_response['result']

        # Store conversation
        st.session_state["user_prompt_history"].append(prompt)
        st.session_state["chat_answers_history"].append(formatted_response)
        st.session_state["chat_history"].append(("human", prompt))
        st.session_state["chat_history"].append(("ai", generated_response["result"]))

if st.session_state["chat_answers_history"]:
    # Add a scrollable chat container
    st.markdown(
        """
        <style>
        .chat-container {
            max-height: 500px; /* adjust as needed */
            overflow-y: auto;
            display: flex;
            flex-direction: column-reverse; /* NEWEST AT TOP */
            padding: 10px;
            border: 1px solid #ccc;
            border-radius: 10px;
            background-color: #f9f9f9;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Open container
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)

    # Show conversation (reversed: newest → oldest)
    for user_query, generated_response in zip(
        reversed(st.session_state["user_prompt_history"]),
        reversed(st.session_state["chat_answers_history"]),
    ):
        st.chat_message("user").write(user_query)
        st.chat_message("assistant").write(generated_response)

    # Close container
    st.markdown("</div>", unsafe_allow_html=True)