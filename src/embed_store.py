"""
embed_store.py
Step 2 of the RAG pipeline: create embeddings and build a FAISS index.
"""

import os
import pickle

import faiss
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

from ingest import load_document_pages, chunk_pages


# ─────────────────────────────────────────────────────────────
# CONFIG — file paths and model name used throughout this module
# ─────────────────────────────────────────────────────────────
PDF_PATH = "data/nutrition_healthy_living.pdf"
INDEX_PATH = "data/nutrition.index"
CHUNKS_PATH = "data/chunks.pkl"

MODEL_NAME = "all-MiniLM-L6-v2"


def create_embeddings(chunks: list[dict]):
    """
    Convert text chunks into embedding vectors using a local
    sentence-transformer model (no API calls, runs on your machine).
    """
    model = SentenceTransformer(MODEL_NAME)

    # Pull just the text out of each {"text": ..., "page": ...} dict —
    # the embedding model only needs the text, page number is carried
    # separately and re-attached later when saving
    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        show_progress_bar=True,   # visual progress bar for larger documents
        convert_to_numpy=True,    # FAISS expects numpy arrays, not lists
    )
    faiss.normalize_L2(embeddings)
    return embeddings


def build_faiss_index(embeddings):
    """
    Create a FAISS index from embeddings so they can be searched
    by similarity later.
    """
    # embeddings.shape[1] = the length of each vector (e.g. 384 for
    # all-MiniLM-L6-v2) — the index needs to know this dimension upfront
    dimension = embeddings.shape[1]

    # IndexFlatL2 = brute-force exact search using Euclidean (L2) distance.
    # Fine for a small document (25-30 pages); larger corpora would want
    # an approximate index like HNSW for speed.
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    return index


def save_data(index, chunks):
    """
    Persist the FAISS index and the original chunks (with page numbers)
    to disk, so retrieve.py can load them later without re-embedding.
    """
    faiss.write_index(index, INDEX_PATH)

    with open(CHUNKS_PATH, "wb") as file:
        pickle.dump(chunks, file)


def main():
    """
    Runs the full indexing pipeline end-to-end:
    load document -> chunk it -> embed chunks -> build index -> save to disk.
    This corresponds to Steps 1-4 of the overall RAG pipeline diagram.
    """
    print("Loading document...")
    pages = load_document_pages(PDF_PATH)
    print(f"Total pages extracted: {len(pages)}")

    chunks = chunk_pages(pages)
    print(f"Number of chunks: {len(chunks)}")

    print("Loading embedding model...")
    embeddings = create_embeddings(chunks)
    print(f"Embedding shape: {embeddings.shape}")

    print("Building FAISS index...")
    index = build_faiss_index(embeddings)

    save_data(index, chunks)

    print("\nEmbedding and FAISS indexing completed!")
    print(f"FAISS index saved to: {INDEX_PATH}")
    print(f"Chunks saved to: {CHUNKS_PATH}")


if __name__ == "__main__":
    main()