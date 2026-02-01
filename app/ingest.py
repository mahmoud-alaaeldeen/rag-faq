# app/ingest.py

from pathlib import Path
from langchain_community.vectorstores import FAISS
from app.embeddings import get_embeddings
from app.config import VECTORSTORE_DIR

DATA_DIR = Path("data")  # where egypt.txt lives


def ingest_file():
    texts = []

    for file in DATA_DIR.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            texts.append(f.read())

    if not texts:
        raise ValueError("No text files found in data/")

    embeddings = get_embeddings()

    vectorstore = FAISS.from_texts(texts, embeddings)
    vectorstore.save_local(VECTORSTORE_DIR)

    print("✅ Vectorstore created successfully")


if __name__ == "__main__":
    ingest_file()