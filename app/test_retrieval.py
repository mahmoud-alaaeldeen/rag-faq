from pathlib import Path
import os
from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_openai import AzureOpenAIEmbeddings

# --------------------------------------------------
# ENV
# --------------------------------------------------
load_dotenv()

# --------------------------------------------------
# PATHS
# --------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent  # backend/
VECTORSTORE_DIR = BASE_DIR / "data" / "vectorstore"

print(f"📂 BASE_DIR        = {BASE_DIR}")
print(f"📂 VECTORSTORE_DIR = {VECTORSTORE_DIR}")

if not VECTORSTORE_DIR.exists():
    raise FileNotFoundError(f"Vectorstore folder not found: {VECTORSTORE_DIR}")

if not (VECTORSTORE_DIR / "index.faiss").exists():
    raise FileNotFoundError("index.faiss not found")

if not (VECTORSTORE_DIR / "index.pkl").exists():
    raise FileNotFoundError("index.pkl not found")

print("✅ Vectorstore files found")

# --------------------------------------------------
# EMBEDDINGS
# --------------------------------------------------
embeddings = AzureOpenAIEmbeddings(
    azure_deployment=os.getenv("AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT"),
    openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

# --------------------------------------------------
# LOAD FAISS
# --------------------------------------------------
vectorstore = FAISS.load_local(
    folder_path=str(VECTORSTORE_DIR),
    embeddings=embeddings,
    allow_dangerous_deserialization=True,
)

print("✅ FAISS index loaded successfully")

# --------------------------------------------------
# TEST QUERY
# --------------------------------------------------
query = "What is Egypt?"
docs = vectorstore.similarity_search(query, k=2)

print("\n🔎 Retrieved documents:\n")
for i, doc in enumerate(docs, 1):
    print(f"{i}. {doc.page_content}\n")