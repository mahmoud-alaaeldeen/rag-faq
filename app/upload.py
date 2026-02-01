from fastapi import APIRouter, UploadFile, File
from pypdf import PdfReader
from app.vector_store import add_texts_to_index

router = APIRouter(prefix="/upload", tags=["Upload"])


@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    if file.filename.endswith(".pdf"):
        reader = PdfReader(file.file)
        text = "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    elif file.filename.endswith(".txt"):
        text = (await file.read()).decode("utf-8")

    else:
        return {"error": "Only PDF and TXT files are supported"}

    add_texts_to_index([text])

    return {
        "filename": file.filename,
        "status": "Uploaded and indexed successfully"
    }