import streamlit as st

from src.pdf_processor import extract_text_from_pdf, get_full_text
from src.rag_engine import (
    split_into_chunks,
    search_relevant_chunks,
    generate_answer,
    generate_summary
)
from src.database import (
    create_database,
    save_chat,
    get_chat_history
)
from src.voice_reader import generate_voice

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

create_database()

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #17365d;
}
.subtitle {
    color: #64748b;
    font-size: 17px;
}
.info-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
.stButton button {
    border-radius: 8px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("📚 DocuMind AI")
    st.caption("Intelligent Document Assistant")
    st.divider()

    st.subheader("Features")
    st.write("📄 PDF Text Extraction")
    st.write("📝 AI Document Summary")
    st.write("💬 Chat with PDF")
    st.write("🔍 Smart Document Search")
    st.write("📚 Source Page References")
    st.write("🔊 English Voice Reading")
    st.write("🕘 Chat History")

    st.divider()
    st.caption("Powered by Gemini AI and Streamlit")

# Main dashboard
st.markdown(
    '<div class="main-title">Welcome to DocuMind AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload, understand and interact with your documents using AI.</div>',
    unsafe_allow_html=True
)

st.write("")

uploaded_file = st.file_uploader(
    "📤 Upload your PDF document",
    type=["pdf"]
)

st.info("🔊 Voice reading language: English")

def show_voice_player(text, key):
    if st.button("🔊 Read Aloud", key=key):
        try:
            with st.spinner("Generating voice..."):
                audio_path = generate_voice(text, "en")

                with open(audio_path, "rb") as audio_file:
                    audio_bytes = audio_file.read()

                st.audio(audio_bytes, format="audio/mp3")

        except Exception as e:
            st.error(f"Voice Error: {e}")

if uploaded_file is not None:

    with st.spinner("Processing your PDF..."):
        pages = extract_text_from_pdf(uploaded_file)
        full_text = get_full_text(pages)
        chunks = split_into_chunks(pages)

    if not pages:
        st.warning("No readable text found in this PDF.")

    else:
        st.success("PDF processed successfully!")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Total Pages", len(pages))

        with col2:
            st.metric("Text Chunks", len(chunks))

        with col3:
            st.metric("Document Size", f"{uploaded_file.size / 1024:.1f} KB")

        st.divider()

        tab1, tab2, tab3, tab4 = st.tabs([
            "📄 Document",
            "📝 AI Summary",
            "💬 Chat with PDF",
            "🕘 Chat History"
        ])

        with tab1:
            st.subheader("Extracted Document Text")

            st.text_area(
                "PDF Content",
                full_text,
                height=400
            )

        with tab2:
            st.subheader("AI-Powered Document Summary")

            if st.button("✨ Generate Summary"):
                try:
                    with st.spinner("Gemini is analyzing your document..."):
                        summary = generate_summary(full_text)

                    st.session_state["summary"] = summary

                except Exception as e:
                    st.error(f"Summary Error: {e}")

            if st.session_state.get("summary"):
                st.markdown("### Summary Results")
                st.markdown(st.session_state["summary"])

                st.download_button(
                    "⬇️ Download Summary",
                    st.session_state["summary"],
                    file_name="DocuMind_AI_Summary.txt"
                )

                show_voice_player(
                    st.session_state["summary"],
                    "summary_voice"
                )

        with tab3:
            st.subheader("Ask Questions About Your Document")

            question = st.text_input(
                "Enter your question",
                placeholder="Example: What is Artificial Intelligence?"
            )

            if st.button("🔍 Get Answer"):
                if question.strip():
                    try:
                        with st.spinner("Searching document and generating answer..."):
                            results = search_relevant_chunks(
                                question,
                                chunks
                            )

                            answer = generate_answer(
                                question,
                                results
                            )

                            save_chat(question, answer)

                            st.session_state["latest_answer"] = answer
                            st.session_state["latest_results"] = results

                    except Exception as e:
                        st.error(f"Chat Error: {e}")

                else:
                    st.warning("Please enter a question.")

            if st.session_state.get("latest_answer"):
                st.markdown("### 🤖 DocuMind AI Answer")
                st.write(st.session_state["latest_answer"])

                show_voice_player(
                    st.session_state["latest_answer"],
                    "answer_voice"
                )

                results = st.session_state.get(
                    "latest_results", []
                )

                if results:
                    st.markdown("### 📚 Retrieved Sources")

                    for result in results:
                        with st.expander(
                            f"📄 Source Page {result['page']}"
                        ):
                            st.write(result["text"])

                            st.caption(
                                f"Similarity Score: {result['score']:.3f}"
                            )

                else:
                    st.info("No relevant source information was found.")

        with tab4:
            st.subheader("Previous Conversations")

            history = get_chat_history()

            if history:
                for question, answer, created_at in history:
                    with st.expander(f"💬 {question}"):
                        st.write("**Answer:**")
                        st.write(answer)
                        st.caption("Date: " + created_at)

                        show_voice_player(
                            answer,
                            "history_voice_" + str(created_at)
                        )

            else:
                st.info("No chat history available yet.")

else:
    st.info("Upload a PDF to access document analysis and AI chat.")

    st.divider()
    st.subheader("🕘 Previous Conversations")

    history = get_chat_history()

    if history:
        for question, answer, created_at in history:
            with st.expander(f"💬 {question}"):
                st.write("**Answer:**")
                st.write(answer)
                st.caption("Date: " + created_at)

    else:
        st.info("No previous conversations yet.")

st.divider()

st.caption(
    "DocuMind AI | Intelligent Document Analysis & Conversational AI"
)