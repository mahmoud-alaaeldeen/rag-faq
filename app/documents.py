import logging
from pypdf import PdfReader

logger = logging.getLogger(__name__)

def extract_text_from_file(file):
    if file.filename.endswith(".txt"):
        text = file.file.read().decode("utf-8")
        return text

    elif file.filename.endswith(".pdf"):
        reader = PdfReader(file.file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

    else:
        raise ValueError("Unsupported file type")