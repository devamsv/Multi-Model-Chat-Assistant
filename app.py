import streamlit as st
import pyperclip
from llm_clients import openai_chat, gemini_chat, groq_chat

st.set_page_config(page_title="Multi Model Chat Assistant")

st.title("🤖 Multi-Model Chat Assistant")

# ----------------------------
# SESSION STATE INITIALIZATION
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_user_prompt" not in st.session_state:
    st.session_state.last_user_prompt = None


# ----------------------------
# SIDEBAR SETTINGS
# ----------------------------

st.sidebar.title("⚙ Settings")

provider = st.sidebar.selectbox(
    "Select LLM Provider",
    ["OpenAI", "Gemini", "Groq"]
)

if provider == "OpenAI":
    model = st.sidebar.selectbox(
        "Select Model",
        ["gpt-4o-mini", "gpt-4"]
    )
elif provider == "Gemini":
    model = st.sidebar.selectbox(
        "Select Model",
        ["gemini-2.5-flash", "gemini-2.5-pro"]
    )
else:  # Groq
    model = st.sidebar.selectbox(
        "Select Model",
        ["llama-3.1-8b-instant", "llama-3.3-70b-versatile", "llama-3.2-3b-preview"]
    )

language = st.sidebar.selectbox(
    "Output Language",
    ["English", "Hindi","Tamil","Telugu","Kannada","Malayalam","Bengali","Marathi","Gujarati","Urdu","Odia"]
)

memory_window = st.sidebar.slider(
    "Memory Window (messages)",
    1,
    10,
    5
)
st.sidebar.caption(
    "Only the last selected messages are used as context. Older messages may not affect the AI response."
)
st.sidebar.markdown("---")

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# ----------------------------
# DISPLAY CHAT HISTORY
# ----------------------------

for i, msg in enumerate(st.session_state.messages):

    with st.chat_message(msg["role"]):

        st.write(msg["content"])

        # Copy button only for assistant messages
        if msg["role"] == "assistant":

            if st.button(f"📋 Copy {i}"):

                pyperclip.copy(msg["content"])
                st.success("Copied to clipboard!")


# ----------------------------
# REGENERATE RESPONSE
# ----------------------------

if st.session_state.messages:

    if st.button("🔄 Regenerate Response"):

        # Remove last assistant message
        if st.session_state.messages[-1]["role"] == "assistant":
            st.session_state.messages.pop()

        # Use last user prompt again
        last_prompt = st.session_state.last_user_prompt

        if last_prompt:

            context = st.session_state.messages[-memory_window:]

            system_instruction = {
                "role": "system",
                "content": f"Respond only in {language}"
            }

            context = [system_instruction] + context

            if provider == "OpenAI":
                response = openai_chat(model, context)
            elif provider == "Gemini":
                response = gemini_chat(model, context)
            else:
                response = groq_chat(model, context)

            st.session_state.messages.append(
                {"role": "assistant", "content": response}
            )

            st.rerun()


# ----------------------------
# USER INPUT
# ----------------------------

prompt = st.chat_input("Ask something...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    st.session_state.last_user_prompt = prompt

    # Prepare context memory
    context = st.session_state.messages[-memory_window:]

    system_instruction = {
        "role": "system",
        "content": f"Respond only in {language}"
    }

    context = [system_instruction] + context

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            if provider == "OpenAI":
                response = openai_chat(model, context)
            elif provider == "Gemini":
                response = gemini_chat(model, context)
            else:
                response = groq_chat(model, context)

            st.write(response)

    # Save response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )