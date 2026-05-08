# SmartDoc Assistant

SmartDoc Assistant is a lightweight AI-assisted search tool for technical PDF documents.

It allows users to upload a PDF, ask natural-language questions, and retrieve the most relevant sections from the document using TF-IDF similarity search.

## Motivation

Technical information is often hidden inside long manuals, datasheets, reports, and project documents. This project explores how a simple document assistant can help users search and understand technical documents more efficiently.

The goal is to build a beginner-friendly and explainable prototype, rather than a complex black-box AI system.

## Features

- Upload a PDF technical document
- Extract text from the PDF using PyMuPDF
- Split document text into smaller chunks
- Ask natural-language questions
- Retrieve the top 3 most relevant document sections
- Display source evidence with similarity scores
- Summarise document content
- Generate a simple FAQ
- Explain document content in a simple way

## Tech Stack

- Python
- Streamlit
- PyMuPDF
- scikit-learn
- NumPy

## How It Works

```text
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