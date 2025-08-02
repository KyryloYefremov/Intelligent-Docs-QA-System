from typing import List
from langchain.schema import Document
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings


def build_vectorstore(docs: List[Document]) -> Chroma:
    """
    Embeds and stores the documents in a Chroma vector store.

    Args:
        docs (List[Document]): Chunked LangChain Documents.

    Returns:
        Chroma: Vector store object for retrieval.
    """
    
    # Initialize embeddings
    embeddings = OpenAIEmbeddings()

    # Create Chroma vector store from documents
    vector_store = Chroma.from_documents(docs, embeddings)

    return vector_store