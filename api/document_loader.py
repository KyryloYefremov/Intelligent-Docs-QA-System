from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document


from typing import List

def load_and_split_documents(file_paths: List[str]) -> List[Document]:
    """
    Loads PDFs from file paths and splits them into chunks.

    Args:
        file_paths (List[str]): List of local paths to PDF files.

    Returns:
        List[Document]: List of chunked LangChain Document objects.
    """

    # Load each PDF
    loaders = [PyPDFLoader(file_path) for file_path in file_paths]
    
    # Combine all documents into one list
    documents: List[Document] = []
    for loader in loaders:
        documents.extend(loader.load())
    
    print(f"Loaded {len(documents)} pages total")

    # Apply text splitting with metadata preserved
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = text_splitter.split_documents(documents)

    return chunks