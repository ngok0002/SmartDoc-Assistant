import streamlit as st
import fitz  # PyMuPDF
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from an uploaded PDF file.
    """
    text = ""

    try:
        pdf_document = fitz.open(stream=uploaded_file.read(), filetype="pdf")

        for page_num, page in enumerate(pdf_document):
            page_text = page.get_text()

            if page_text:
                text += f"\n\n[Page {page_num + 1}]\n"
                text += page_text

        pdf_document.close()
        return text

    except Exception as error:
        st.error(f"Error reading PDF: {error}")
        return ""


def split_text_into_chunks(text, max_words=120):
    """
    Split document text into smaller chunks.
    """
    words = text.split()
    chunks = []

    for i in range(0, len(words), max_words):
        chunk_words = words[i:i + max_words]
        chunk = " ".join(chunk_words)

        if len(chunk.strip()) > 50:
            chunks.append(chunk)

    return chunks


def retrieve_relevant_chunks(question, chunks, top_k=3):
    """
    Retrieve top relevant chunks using TF-IDF and cosine similarity.
    """
    if not question.strip() or not chunks:
        return []

    documents = chunks + [question]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    question_vector = tfidf_matrix[-1]
    chunk_vectors = tfidf_matrix[:-1]

    similarities = cosine_similarity(question_vector, chunk_vectors).flatten()

    top_indexes = similarities.argsort()[::-1][:top_k]

    results = []

    for index in top_indexes:
        results.append({
            "chunk": chunks[index],
            "score": similarities[index]
        })

    return results


def generate_simple_answer(relevant_chunks):
    """
    Generate a simple extractive answer from the most relevant chunk.
    """
    if not relevant_chunks:
        return "I could not find relevant information in the document."

    best_chunk = relevant_chunks[0]["chunk"]
    best_score = relevant_chunks[0]["score"]

    if best_score < 0.05:
        return (
            "I could not find a clearly relevant answer in the document. "
            "Please try asking a more specific question."
        )

    return (
        "Based on the most relevant section of the document, the answer is likely related to:\n\n"
        f"{best_chunk}"
    )


def summarise_document(chunks, max_chunks=5):
    """
    Create a simple summary using the first few chunks.
    """
    if not chunks:
        return "No readable document content found."

    summary = "Here is a simple overview based on the beginning of the document:\n\n"

    for i, chunk in enumerate(chunks[:max_chunks], start=1):
        summary += f"{i}. {chunk[:400]}...\n\n"

    return summary


def generate_simple_faq(chunks):
    """
    Generate a simple FAQ from document chunks.
    """
    if not chunks:
        return "No readable document content found."

    faq = "Simple FAQ generated from the document:\n\n"

    for i, chunk in enumerate(chunks[:5], start=1):
        faq += f"Q{i}: What is one key point from this section?\n"
        faq += f"A{i}: {chunk[:300]}...\n\n"

    return faq


def explain_document_simply(chunks):
    """
    Explain document content in a simple way.
    """
    if not chunks:
        return "No readable document content found."

    explanation = (
        "This document contains technical information. "
        "SmartDoc Assistant extracts the text and splits it into smaller sections "
        "so users can search and understand it more easily.\n\n"
        "Some starting information from the document:\n\n"
    )

    for i, chunk in enumerate(chunks[:3], start=1):
        explanation += f"{i}. {chunk[:350]}...\n\n"

    return explanation


st.set_page_config(
    page_title="SmartDoc Assistant",
    page_icon="📄",
    layout="wide"
)

st.title("📄 SmartDoc Assistant")
st.subheader("A simple AI-assisted search tool for technical PDF documents")

st.write(
    "Upload a technical PDF, ask a question, and the app will retrieve the most relevant sections "
    "using TF-IDF similarity search."
)

st.sidebar.title("Document Tools")

uploaded_file = st.sidebar.file_uploader("Upload a PDF document", type=["pdf"])

st.sidebar.markdown("---")
st.sidebar.write("Preset actions:")

summarise_button = st.sidebar.button("Summarise document")
faq_button = st.sidebar.button("Generate simple FAQ")
explain_button = st.sidebar.button("Explain document simply")

if uploaded_file is not None:
    with st.spinner("Extracting text from PDF..."):
        extracted_text = extract_text_from_pdf(uploaded_file)

    if not extracted_text.strip():
        st.error("No readable text was found in this PDF. Please try another document.")
    else:
        chunks = split_text_into_chunks(extracted_text)

        st.success(f"Document uploaded successfully. Extracted {len(chunks)} text chunks.")

        left_col, right_col = st.columns([2, 1])

        with left_col:
            st.markdown("## Ask a Question")

            question = st.text_input(
                "Enter your question about the document:",
                placeholder="Example: What are the key safety requirements?"
            )

            search_button = st.button("Search Document")

            if search_button:
                if not question.strip():
                    st.warning("Please enter a question first.")
                else:
                    relevant_chunks = retrieve_relevant_chunks(question, chunks, top_k=3)
                    answer = generate_simple_answer(relevant_chunks)

                    st.markdown("### Answer")
                    st.write(answer)

                    st.markdown("### Source Evidence")

                    for i, result in enumerate(relevant_chunks, start=1):
                        with st.expander(f"Source {i} | Similarity score: {result['score']:.3f}"):
                            st.write(result["chunk"])

        with right_col:
            st.markdown("## Document Preview")

            with st.expander("View extracted text preview"):
                st.write(extracted_text[:3000] + "...")

        st.markdown("---")
        st.markdown("## Preset Action Output")

        if summarise_button:
            st.markdown("### Document Summary")
            st.write(summarise_document(chunks))

        if faq_button:
            st.markdown("### Simple FAQ")
            st.write(generate_simple_faq(chunks))

        if explain_button:
            st.markdown("### Simple Explanation")
            st.write(explain_document_simply(chunks))

else:
    st.info("Please upload a PDF document from the sidebar to begin.")

    st.markdown("## How it works")

    st.code(
        """
PDF Upload
   ↓
Text Extraction
   ↓
Text Chunking
   ↓
TF-IDF Vectorization
   ↓
Cosine Similarity Search
   ↓
Top Relevant Sections
   ↓
Simple Answer + Source Evidence
        """
    )