import streamlit as st
import tempfile

# from api.document_loader import load_and_split_documents
# from api.vector_store import build_vectorstore
# from api.qa_engine import get_qa_chain

# --- Streamlit Config ---
st.set_page_config(page_title="📄 Document QA", layout="wide")
st.title("📄 Intelligent Document QA System")

# --- Upload PDFs ---
uploaded_files = st.file_uploader("Upload one or more PDF files", type="pdf", accept_multiple_files=True)

# --- Question Input ---
query = st.text_input("Ask a question about the documents:")

# --- QA Logic ---
