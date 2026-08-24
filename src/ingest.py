"""
ingest.py
Step 1 of the RAG pipeline: load the document (PDF or text) and split it into
overlapping chunks, tracking page numbers so answers can cite an actual page.
"""

from pathlib import Path
from pypdf import PdfReader
from transformers import AutoTokenizer


TOKENIZER_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
_tokenizer = None


def get_tokenizer():
    """Load the embedding model tokenizer only when chunking is needed."""
    global _tokenizer

    if _tokenizer is None:
        _tokenizer = AutoTokenizer.from_pretrained(TOKENIZER_MODEL_NAME)

    return _tokenizer


# ─────────────────────────────────────────────────────────────
# LOADING FUNCTIONS
# Each of these reads a document and returns page-level text,
# so page numbers survive all the way through to citations later.
# ─────────────────────────────────────────────────────────────

def load_pdf_pages(pdf_path: str) -> list[tuple[int, str]]:
    """
    Extract text from a PDF, one entry per page, preserving page numbers.
    Returns a list like [(1, "page 1 text..."), (2, "page 2 text..."), ...]
    """
    reader = PdfReader(pdf_path)
    pages = []

    # enumerate(..., start=1) so page numbers match what a human would
    # see in a PDF viewer (page 1, not page 0)
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        # Some PDF pages (e.g. pure-image pages) return None instead of
        # an empty string — skip those instead of crashing or storing None
        if text:
            pages.append((i, text))

    return pages


def load_text_pages(text_path: str) -> list[tuple[int, str]]:
    """
    Load a plain .txt file as a single "page" (page number 1),
    since plain text files have no page concept of their own.
    """
    text = Path(text_path).read_text(encoding="utf-8")
    return [(1, text)]


def load_document_pages(path: str) -> list[tuple[int, str]]:
    """
    Entry point for loading ANY supported document type.
    Looks at the file extension and routes to the right loader.
    Satisfies FR1 (PDF or text input) from the PRD.
    """
    if path.lower().endswith(".pdf"):
        return load_pdf_pages(path)
    elif path.lower().endswith(".txt"):
        return load_text_pages(path)
    else:
        # Fail loudly and clearly rather than silently doing the wrong thing
        raise ValueError(f"Unsupported file type: {path}")


def load_pdf_text(pdf_path: str) -> str:
    """
    Extract all text from a PDF file as ONE single string (no page tracking).
    Kept only for quick manual sanity checks — the real pipeline uses
    load_document_pages() instead, which preserves page numbers.
    """
    reader = PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
    return full_text


# ─────────────────────────────────────────────────────────────
# CHUNKING FUNCTIONS
# ─────────────────────────────────────────────────────────────

def chunk_text(text: str, chunk_size: int = 200, overlap: int = 40) -> list[str]:
    """
    Split a single string of text into overlapping chunks.

    chunk_size: maximum number of embedding-model tokens per chunk
    overlap: number of tokens shared between consecutive chunks,
             so a fact split across a chunk boundary isn't lost entirely
    """
    # Collapse all whitespace (including newlines/paragraph breaks) into
    # single spaces — simplifies chunking but does mean paragraph
    # boundaries are lost before splitting happens
    text = text.strip()

    tokenizer = get_tokenizer()
    chunks = []
    separators = ["\n\n", "\n", ". ", " "]
    remaining_text = text

    # Slide a window across the text: each loop grabs chunk_size
    # characters, then moves forward by (chunk_size - overlap) so the
    # next chunk repeats the last `overlap` characters of this one
    while remaining_text:
        token_data = tokenizer(
            remaining_text,
            add_special_tokens=False,
            return_offsets_mapping=True,
            verbose=False,
        )
        offsets = token_data["offset_mapping"]

        if len(offsets) <= chunk_size:
            chunks.append(" ".join(remaining_text.split()))
            break

        max_token_end = offsets[chunk_size - 1][1]
        minimum_preferred_length = max_token_end // 2

        split_at = None
        for separator in separators:
            position = remaining_text.rfind(separator, 0, max_token_end + 1)
            if position >= minimum_preferred_length:
                split_at = position + len(separator)
                break

        if split_at is None:
            split_at = max_token_end

        chunk = remaining_text[:split_at].strip()
        if chunk:
            chunks.append(" ".join(chunk.split()))

        chunk_offsets = tokenizer(
            chunk,
            add_special_tokens=False,
            return_offsets_mapping=True,
            verbose=False,
        )["offset_mapping"]
        if overlap <= 0 or len(chunk_offsets) <= overlap:
            next_start = len(chunk)
        else:
            overlap_token_start = max(len(chunk_offsets) - overlap, 0)
            next_start = chunk_offsets[overlap_token_start][0]
        remaining_text = remaining_text[next_start:].lstrip()

    return chunks


def chunk_pages(pages: list[tuple[int, str]], chunk_size: int = 200, overlap: int = 40) -> list[dict]:
    """
    Split each page's text into overlapping chunks, tagging every chunk
    with the page number it came from — this is what makes real
    page-level citations possible later in rag.py (satisfies FR7).

    Returns a list of {"text": ..., "page": ...} dicts, e.g.:
    [{"text": "...", "page": 1}, {"text": "...", "page": 1}, {"text": "...", "page": 2}]
    """
    all_chunks = []

    # Chunk each page independently (rather than chunking the whole
    # document as one blob) so every resulting chunk can be traced
    # back to exactly one page
    for page_number, page_text in pages:
        page_chunks = chunk_text(page_text, chunk_size=chunk_size, overlap=overlap)
        for chunk in page_chunks:
            all_chunks.append({"text": chunk, "page": page_number})

    return all_chunks


# ─────────────────────────────────────────────────────────────
# MANUAL TEST BLOCK
# Lets you run `python ingest.py` directly to sanity-check chunking
# in isolation, without touching embeddings or the vector store.
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    pdf_path = "data/nutrition_healthy_living.pdf"

    pages = load_document_pages(pdf_path)
    print(f"Total pages extracted: {len(pages)}")

    chunks = chunk_pages(pages)
    print(f"Number of chunks created: {len(chunks)}")

    print("\n--- First chunk preview ---")
    print(f"(page {chunks[0]['page']})")
    print(chunks[0]["text"])

    print("\n--- Second chunk preview ---")
    print(f"(page {chunks[1]['page']})")
    print(chunks[1]["text"])