from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict


def split_text_into_chunks(text: str, max_words: int = 120) -> List[str]:
    """
    Slide a window of max_words over the document to create overlapping chunks.
    Smaller chunks keep each TF-IDF vector focused on a single topic.
    """
    words = text.split()
    chunks = []
    for i in range(0, len(words), max_words):
        chunk = " ".join(words[i : i + max_words])
        if len(chunk.strip()) > 50:  # skip near-empty trailing chunks
            chunks.append(chunk)
    return chunks


def retrieve_relevant_chunks(question: str, chunks: List[str], top_k: int = 3) -> List[Dict]:
    """
    TF-IDF + cosine similarity search.

    Steps:
      1. Append the question to the chunk list so they share the same vocabulary.
      2. TF-IDF turns every string into a sparse vector of weighted word frequencies.
      3. Cosine similarity scores how aligned the question vector is with each chunk.
      4. Return the top_k highest-scoring chunks.
    """
    if not question.strip() or not chunks:
        return []

    all_docs = chunks + [question]
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(all_docs)

    question_vec = tfidf_matrix[-1]
    chunk_vecs = tfidf_matrix[:-1]
    scores = cosine_similarity(question_vec, chunk_vecs).flatten()

    top_indices = scores.argsort()[::-1][:top_k]
    return [{"chunk": chunks[i], "score": float(scores[i])} for i in top_indices]


def generate_simple_answer(relevant_chunks: List[Dict]) -> str:
    """Return an extractive answer from the best-matching chunk."""
    if not relevant_chunks:
        return "I could not find relevant information in the document."

    best = relevant_chunks[0]
    if best["score"] < 0.05:
        return (
            "I could not find a clearly relevant answer. "
            "Try rephrasing your question or using more specific keywords."
        )

    return "Based on the most relevant section of the document:\n\n" + best["chunk"]


def summarise_document(chunks: List[str], max_chunks: int = 5) -> str:
    if not chunks:
        return "No readable content found."
    sections = "\n\n".join(
        f"{i}. {chunk[:400]}..." for i, chunk in enumerate(chunks[:max_chunks], 1)
    )
    return "Here is a simple overview based on the beginning of the document:\n\n" + sections


def generate_simple_faq(chunks: List[str]) -> str:
    if not chunks:
        return "No readable content found."
    pairs = []
    for i, chunk in enumerate(chunks[:5], 1):
        pairs.append(f"Q{i}: What is a key point from this section?")
        pairs.append(f"A{i}: {chunk[:300]}...\n")
    return "Simple FAQ generated from the document:\n\n" + "\n".join(pairs)


def generate_key_points(chunks: List[str]) -> str:
    if not chunks:
        return "No readable content found."
    bullets = "\n".join(f"• {chunk[:250]}..." for chunk in chunks[:6])
    return "Key points extracted from the document:\n\n" + bullets


def explain_document_simply(chunks: List[str]) -> str:
    if not chunks:
        return "No readable content found."
    intro = (
        "This document contains technical information. "
        "Below are the opening sections presented in plain form:\n\n"
    )
    body = "\n\n".join(f"{i}. {chunk[:350]}..." for i, chunk in enumerate(chunks[:3], 1))
    return intro + body
