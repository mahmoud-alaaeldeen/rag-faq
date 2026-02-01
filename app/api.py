# app/api.py

import shutil
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException

from app.ingest import ingest_documents  # we will call your existing logic

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Document RAG API")


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")

    file_path = DATA_DIR / file.filename

    # Save file to data/
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Rebuild vectorstore (auto re-embed)
    ingest_documents()

    return {
        "message": "File uploaded and ingested successfully",
        "filename": file.filename,
    }