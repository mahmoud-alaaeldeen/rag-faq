from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.llm import generate_answer
from app.vector_store import get_all_texts
from app.upload import router as upload_router

app = FastAPI(title="RAG FAQ")

# CORS (needed for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)


class QueryRequest(BaseModel):
    question: str


@app.post("/query")
def query(request: QueryRequest):
    docs = get_all_texts()

    if not docs:
        return {
            "answer": "No documents uploaded yet."
        }

    answer = generate_answer(request.question, docs)

    return {
        "answer": answer
    }