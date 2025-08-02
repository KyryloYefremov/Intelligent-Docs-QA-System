from typing import List
from langchain.schema import Document
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
import os

# Optional: make this configurable later
PERSIST_DIRECTORY = "data/vectorstore"


def build_vectorstore(docs: List[Document], persist: bool = False) -> Chroma:
    """
    Embeds and stores the documents in a Chroma vector store.

    Args:
        docs (List[Document]): Chunked LangChain Documents.
        persist (bool): Whether to persist the vector store to disk.

    Returns:
        Chroma: Vector store object for retrieval.
    """
    
    # Initialize embeddings
    embeddings = OpenAIEmbeddings()

    # Create Chroma vector store from documents
    vector_store = Chroma.from_documents(docs, embeddings, persist_directory=PERSIST_DIRECTORY if persist else None)

    # If persist=True, save to disk
    if persist:
        vector_store.persist()

    return vector_store