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

# PDF upload in the sidebar
file = st.sidebar.file_uploader("Upload your own PDF (max 5 MB)", type="pdf")
st.sidebar.caption("Text is sent to Google's Gemini. Don't upload private files.")
store = None

if file:
    if file.size > 5_000_000:
        st.sidebar.error("File is too large.")
        st.stop()
    if st.session_state.get("file_id") != file.file_id:
        try:
            load_rag()
            from rag import embeddings
            from upload import build_store
            st.session_state.store = build_store(file.name, file.getvalue(), embeddings)
            st.session_state.file_id = file.file_id
        except Exception as error:
            print("Upload error:", str(error)[:300], flush=True)
            st.sidebar.error("Could not read this PDF. Use a text PDF of 20 pages or fewer, or try again later.")
            st.stop()
    store = st.session_state.store
    st.sidebar.success("Answering from your PDF")
# Agent demo
st.sidebar.divider()
st.sidebar.subheader("Agent demo (simulated database)")
st.session_state.setdefault("runs", 0)

if st.sidebar.button("Investigate stuck users"):
    if st.session_state.runs >= 3:
        st.sidebar.warning("Demo limit: 3 investigations per visit.")
    else:
        st.session_state.runs += 1
        try:
            with st.spinner("Agent is investigating..."):
                load_rag()
                import make_db  # creates the practice database
                from agent import investigate
                st.session_state.report = investigate("Why are users stuck?")
        except Exception as error:
            print("Agent error:", str(error)[:300], flush=True)
            st.error("The agent could not finish. Please try again in a minute.")

if "report" in st.session_state:
    answer, used = st.session_state.report
    with st.expander("Agent report", expanded=True):
        st.caption("Tools used: " + ", ".join(used))
        st.markdown(answer)
# Chat
if "history" not in st.session_state:
    st.session_state.history = []

for role, text in st.session_state.history:
    st.chat_message(role).write(text)

question = st.chat_input("Ask a question", max_chars=300)

if question:
    st.chat_message("user").write(question)
    try:
        answer = load_rag()(question, store)
    except Exception as error:
        print("Error:", str(error)[:300], flush=True)
        answer = f"Sorry, something went wrong ({type(error).__name__})."
    st.chat_message("assistant").write(answer)
    st.session_state.history += [("user", question), ("assistant", answer)]