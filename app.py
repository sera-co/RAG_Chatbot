
import streamlit as st

import assistant_core

st.set_page_config(page_title="StudyMate AI", page_icon="📚", layout="centered")

st.title("📚 StudyMate AI")
st.caption("Your personal AI study planning assistant.")

st.sidebar.title("Settings")
st.sidebar.write("Bring your own Gemini API key.")

api_key = st.sidebar.text_input(
    "Your Gemini API key",
    type="password",
    help="Get a free key at aistudio.google.com."
)

st.sidebar.caption("Your key stays in this browser session and is never saved.")

if st.sidebar.button("Clear chat"):
    st.session_state.pop("chat", None)
    st.session_state.pop("history", None)
    st.rerun()

st.markdown(
    "Ask me to plan your exam preparation, calculate days until an exam, "
    "or divide your study hours between subjects!"
)

if not api_key:
    st.info("Enter your Gemini API key in the sidebar to start chatting.")
    st.stop()

if "chat" not in st.session_state:
    st.session_state.chat = []
    st.session_state.history = []

for role, text, used in st.session_state.chat:
    with st.chat_message(role):
        st.write(text)

        if used:
            with st.expander("Tools used"):
                for u in used:
                    st.markdown(f"**{u['tool']}** with `{u['args']}`")
                    st.caption(f"Result: {u['result'][:300]}")

question = st.chat_input("Ask StudyMate AI about your studies...")

if question:
    st.session_state.chat.append(("user", question, None))

    try:
        llm = assistant_core.make_llm(api_key)

        answer, used, st.session_state.history = assistant_core.run_turn(
            llm,
            st.session_state.history,
            question
        )

    except Exception as e:
        answer = (
            f"Something went wrong ({type(e).__name__}). "
            "Please check your API key and try again."
        )
        used = []

    st.session_state.chat.append(("assistant", answer, used))
    st.rerun()
