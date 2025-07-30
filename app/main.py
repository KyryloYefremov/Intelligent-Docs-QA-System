import streamlit as st
import tempfile
import sys
import os

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.document_loader import load_and_split_documents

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
if uploaded_files:
    # Save uploaded files temporarily
    temp_files = []
    for uploaded_file in uploaded_files:
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        tmp.write(uploaded_file.read())
        tmp.close()
        temp_files.append(tmp.name)
    
    # Load and split documents using temporary file paths
    chunked_documents = load_and_split_documents(temp_files)
    st.success(f"Loaded {len(chunked_documents)} chunks from {len(uploaded_files)} document(s).")
    
    # Clean up temporary files
    import os
    for temp_file in temp_files:
        try:
            os.unlink(temp_file)
        except OSError:
            pass