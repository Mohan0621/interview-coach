from rag.loader import load_job_description, split_documents
from rag.retriever import create_vector_store, create_retriever

def setup_multi_source_rag(sources: dict):
    """Setup RAG with multiple document sources."""

    all_docs = []

    for source_type, path in sources.items():
        docs = load_job_description(path)
        for doc in docs:
            doc.metadata['source_type'] = source_type
        all_docs.extend(docs)

    chunks = split_documents(all_docs)
    vector_store = create_vector_store(chunks)

    return create_retriever(vector_store, k=5)

# Usage
retriever = setup_multi_source_rag({
    "job_description": "data/jd.txt",
    "company_values": "data/values.txt",
    "tech_stack": "data/tech_stack.md"
})