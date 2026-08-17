"""
ingest.py
Step 1 of the RAG pipeline: load the PDF and split it into overlapping chunks.
"""

from pypdf import PdfReader


def load_pdf_text(pdf_path: str) -> str:
    """Extract all text from a PDF file as a single string."""
    reader = PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
    return full_text


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 150) -> list[str]:
    """
    Split text into overlapping chunks.

    chunk_size: approximate number of characters per chunk
    overlap: number of characters shared between consecutive chunks,
             so a fact split across a chunk boundary isn't lost entirely
    """
    # Normalize whitespace a bit
    text = " ".join(text.split())

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        # Move the window forward, leaving `overlap` characters of repeat
        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":
    # Quick manual test — run this file directly to sanity check chunking
    pdf_path = "data/nutrition_healthy_living.pdf"
    text = load_pdf_text(pdf_path)
    print(f"Total characters extracted: {len(text)}")

    chunks = chunk_text(text)
    print(f"Number of chunks created: {len(chunks)}")
    print("\n--- First chunk preview ---")
    print(chunks[0])
    print("\n--- Second chunk preview (should overlap with first) ---")
    print(chunks[1])