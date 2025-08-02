from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain_openai import OpenAI
from pydantic import SecretStr
import os


def get_qa_chain(vector_store: Chroma) -> RetrievalQA:
    """
    Creates a QA chain using the given vector store.

    Args:
        vector_store (Chroma): Vector store containing embedded documents.

    Returns:
        RetrievalQA: A LangChain QA chain.
    """
    
    # Init retriever with 4 nearest neighbors
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})

    # Init LLM
    OPENAI_API_KEY = SecretStr(os.getenv("OPENAI_API_KEY"))
    llm = OpenAI(
        temperature=0.0,
        model="gpt-4o-mini",
        api_key=OPENAI_API_KEY
    )

    # Build RetrievalQA chain with source documents
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",  # "stuff" chain type for simple retrieval
        retriever=retriever,
        return_source_documents=True
    )

    return qa_chain 