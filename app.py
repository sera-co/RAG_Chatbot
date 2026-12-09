import streamlit as st

from rag_core import (
    load_folder,
    load_uploads,
    build_store,
    make_llm,
    ask,
    FALLBACK,
)

st.set_page_config(
    page_title="FinanceWise",
    page_icon="💰",
    layout="centered"
)

st.title("💰 FinanceWise")
st.caption("Your Personal Finance Knowledge Assistant")

st.write(
    "Ask questions about budgeting, saving, and debt management. "
    "FinanceWise answers using only the documents in its knowledge base."
)

# API key
api_key = st.text_input(
    "Enter your Gemini API key",
    type="password",
    help="Your key is used for this session and is not saved by this app."
)

# Document upload
st.subheader("Knowledge Base")

uploaded_files = st.file_uploader(
    "Upload your own PDF, TXT, or Markdown documents",
    type=["pdf", "txt", "md"],
    accept_multiple_files=True
)

if uploaded_files:
    st.caption("Your uploaded documents will be used instead of the sample documents.")

if st.button("Process Documents"):
    if not api_key.strip():
        st.error("Please enter your Gemini API key.")
    else:
        try:
            with st.spinner("Reading and processing documents..."):
                if uploaded_files:
                    documents = load_uploads(uploaded_files)
                else:
                    documents = load_folder("knowledge_base")

                if not documents:
                    st.error("No readable documents found. Please add or upload documents.")
                else:
                    vector_store, chunk_count = build_store(documents, api_key)
                    llm = make_llm(api_key)

                    st.session_state.vector_store = vector_store
                    st.session_state.llm = llm
                    st.session_state.documents_ready = True

                    st.success(
                        f"Knowledge base ready! Processed {len(documents)} pages "
                        f"into {chunk_count} text chunks."
                    )

        except Exception as error:
            st.error(f"Could not process documents: {error}")

st.divider()
st.subheader("Chat with FinanceWise")

# Suggested questions
st.markdown("**Try asking:**")

suggestions = [
    "What is budgeting?",
    "Why is saving important?",
    "What should I consider before taking a loan?"
]

cols = st.columns(3)

for index, suggestion in enumerate(suggestions):
    if cols[index].button(suggestion, key=f"suggestion_{index}"):
        st.session_state.selected_question = suggestion

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View sources"):
                for source in message["sources"]:
                    st.write(
                        f"- {source.metadata.get('source', 'Unknown document')} "
                        f"— Page {source.metadata.get('page', 'Unknown')}"
                    )

if st.session_state.get("documents_ready", False):
    question = st.chat_input("Ask a Personal Finance question...")

    selected_question = st.session_state.pop("selected_question", None)

    if selected_question:
        question = selected_question

    if question:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Searching your documents..."):
                try:
                    answer, sources = ask(
                        question,
                        st.session_state.vector_store,
                        st.session_state.llm
                    )

                    st.markdown(answer)

                    if sources and answer.strip() != FALLBACK:
                        with st.expander("View sources"):
                            for index, source in enumerate(sources, 1):
                                st.write(
                                    f"[{index}] "
                                    f"{source.metadata.get('source', 'Unknown document')} "
                                    f"— Page {source.metadata.get('page', 'Unknown')}"
                                )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as error:
                    st.error(f"Something went wrong: {error}")

else:
    st.info("Enter your Gemini API key and process your documents to start chatting.")

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()