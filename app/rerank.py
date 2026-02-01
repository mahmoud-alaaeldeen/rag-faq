from typing import List

def rerank(question: str, chunks: List[str], top_n: int = 2) -> List[str]:
    """
    Simple keyword-based reranker.
    Keeps chunks that share words with the question.
    """

    question_words = set(question.lower().split())

    scored = []
    for chunk in chunks:
        chunk_words = set(chunk.lower().split())
        score = len(question_words & chunk_words)
        scored.append((score, chunk))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [chunk for score, chunk in scored[:top_n]]