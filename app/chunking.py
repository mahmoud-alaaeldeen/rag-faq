def chunk_text(
    text: str,
    chunk_size: int = 300,
    overlap: int = 50
):
    chunks = []
    start = 0
    chunk_id = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append({
            "text": chunk,
            "chunk_id": chunk_id
        })

        chunk_id += 1
        start = end - overlap

    return chunks