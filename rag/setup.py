from rag.loader import load_job_description, split_documents
from rag.retriever import create_vector_store, create_retriever
from chains.question_genrator import create_question_generator

def setup_interview_rag(job_description_path: str):
    """Complete setup for RAG-powered interviews."""

    # 1. Load documents
    print("Loading job description...")
    docs = load_job_description(job_description_path)

    # 2. Split into chunks
    print("Splitting into chunks...")
    chunks = split_documents(docs, chunk_size=300, chunk_overlap=30)
    print(f"Created {len(chunks)} chunks")

    # 3. Create vector store
    print("Creating embeddings and vector store...")
    vector_store = create_vector_store(chunks)

    # 4. Create retriever
    retriever = create_retriever(vector_store, k=3)

    # 5. Create question generator
    question_generator = create_question_generator(retriever)

    return {
        "vector_store": vector_store,
        "retriever": retriever,
        "question_generator": question_generator
    }