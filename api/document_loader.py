from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document


from typing import List

def load_and_split_documents(file_paths: List[str], file_names: List[str]) -> List[Document]:
    """
    Loads PDFs from file paths and splits them into chunks.

    Args:
        file_paths (List[str]): List of local paths to PDF files.
        file_names (List[str]): List of names corresponding to the PDF files.

    Returns:
        List[Document]: List of chunked LangChain Document objects.
    """

    # Initialize text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = []

    # Load each PDF
    for path, name in zip(file_paths, file_names):
        loader = PyPDFLoader(path)
        documents = loader.load()
        
        # Modify metadata in each document to include the source name
        for doc in documents:
            doc.metadata['source'] = name

        # Split documents into chunks
        chunks.extend(text_splitter.split_documents(documents))

    return chunks