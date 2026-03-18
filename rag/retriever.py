from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from typing import List

def create_vector_store(documents:List[Document], persist_directory:str=None):
     
    embeddings=OllamaEmbeddings(model="raggpt-embedding")

    if persist_directory:
            vector_store=Chroma(
                              embedding_function=embeddings, persist_directory=persist_directory)
          
    else :
        vector_store=Chroma(documents=documents, embedding_function=embeddings)

    return vector_store

def load_vector_store(persist_directory:str):
    embedding=OllamaEmbeddings(model="raggpt-embedding")

    return Chroma(persist_directory=persist_directory,embedding_function=embedding)

def create_retriever(vector_store,k: int =4):
     return vector_store.as_retriever(search_type="similarity", search_kwargs={"k": k})