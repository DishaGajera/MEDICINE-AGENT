import streamlit as st
from agent import run_agent

# Page config
st.set_page_config(
    page_title="💊 Medicine Info Agent",
    page_icon="💊",
    layout="centered"
)

# Title
st.title("💊 Medicine Info Agent")
st.caption("Ask me anything about any medicine!")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
if user_input := st.chat_input("e.g. Tell me about Ibuprofen"):

    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("🔍 Searching medicine database..."):
            try:
                result = run_agent(user_input)
            except Exception as e:
                result = f"Sorry something went wrong: {str(e)}"
            
            st.write(result)

    # Save assistant message
    st.session_state.messages.append({"role": "assistant", "content": result})