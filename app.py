import streamlit as st

st.title("DocuMind")
st.caption("Ask questions about the IT support guides (made-up demo data)")

@st.cache_resource(show_spinner="Reading documents...")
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
                print("Error type:", type(error).__name__, flush=True)
        answer = f"Sorry, something went wrong ({type(error).__name__})."
    st.chat_message("assistant").write(answer)
    st.session_state.history += [("user", question), ("assistant", answer)]