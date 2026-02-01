from pathlib import Path
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from app.config import DOCS_DIR, VECTORSTORE_DIR
from app.embeddings import get_embeddings

def load_documents():
    documents = []

    for file in DOCS_DIR.glob("*.txt"):
        text = file.read_text(encoding="utf-8")
        documents.append(
            Document(
                page_content=text,
                metadata={"source": file.name},
            )
        )

    return documents

def build_vectorstore():
    print(f"DOCS_DIR = {DOCS_DIR}")
    print(f"VECTORSTORE_DIR = {VECTORSTORE_DIR}")

    documents = load_documents()
    print(f"Total documents: {len(documents)}")

    embeddings = get_embeddings()

    vectorstore = FAISS.from_documents(documents, embeddings)

    VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)
    vectorstore.save_local(str(VECTORSTORE_DIR))

    print("✅ Vectorstore built successfully")

if __name__ == "__main__":
    build_vectorstore()