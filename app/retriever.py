# app/retriever.py

from app.vector_store import get_vectorstore

DOCUMENTS = [
    "Egypt is located in North Africa.",
    "Cairo is the capital of Egypt.",
    "The Nile River is the longest river in Africa.",
    "Python is commonly used for backend development."
]


def retrieve_docs(question: str, k: int = 3):
    vectorstore = get_vectorstore(DOCUMENTS)
    docs = vectorstore.similarity_search(question, k=k)

    # IMPORTANT: return strings, not Document objects
    return [d.page_content for d in docs]