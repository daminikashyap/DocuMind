import streamlit as st

st.title("DocuMind")
st.caption("IT support guides (made-up) and selected PostgreSQL manual pages")
st.info("Try: How do I fix a full Linux disk?\n\n"
        "Or: How do I restore a plain text SQL dump?")

@st.cache_resource(show_spinner="Reading documents... the first time can take a few minutes")
def load_rag():
    import ingest  # builds the search database
    from rag import ask
    return ask

if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).write(text)

question = st.chat_input("Ask a question", max_chars=300)

if question:
    st.chat_message("user").write(question)
    try:
        answer = load_rag()(question)
    except Exception as error:
        print("Error:", str(error)[:300], flush=True)
        answer = f"Sorry, something went wrong ({type(error).__name__})."
    st.chat_message("assistant").write(answer)
    st.session_state.history += [("user", question), ("assistant", answer)]