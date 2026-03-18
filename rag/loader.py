from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    Docx2txtLoader,
    DirectoryLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter

from pathlib import Path
def load_job_description(file_path:str):
    path=Path(file_path)

    if path.suffix.lower() == ".pdf":
        loader = PyPDFLoader(file_path)
    elif path.suffix.lower() in [".docx", ".doc"]:
        loader = Docx2txtLoader(file_path)
    else:
        loader=TextLoader(file_path)
    documents = loader.load()

    for doc in documents:
        doc.metadata["source"] = file_path
        doc.metadata["type"] = "job_description"
    return documents

def load_all_documents(directory:str):
    loader=DirectoryLoader(directory, glob="**/*.txt*", loader_cls=TextLoader)
    documents = loader.load()
    return documents
def split_documents(documents, chunk_size=1000, chunk_overlap=200):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap, separators=["\n\n", "\n", " ", ""])
    return text_splitter.split_documents(documents)