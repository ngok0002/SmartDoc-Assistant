import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """
    Extract all text from a PDF supplied as raw bytes.
    Page markers like [Page 1] are included to help with source attribution.
    """
    text = ""
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        for page_num, page in enumerate(doc):
            page_text = page.get_text()
            if page_text:
                text += f"\n\n[Page {page_num + 1}]\n{page_text}"
        doc.close()
    except Exception as e:
        raise ValueError(f"Failed to read PDF: {e}")
    return text
