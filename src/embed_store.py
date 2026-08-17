"""
embed_store.py
Step 2 of the RAG pipeline: create embeddings and build a FAISS index.
"""

import os
import pickle

import faiss
from sentence_transformers import SentenceTransformer

from ingest import load_pdf_text, chunk_text


PDF_PATH = "data/nutrition_healthy_living.pdf"
INDEX_PATH = "data/nutrition.index"
CHUNKS_PATH = "data/chunks.pkl"

MODEL_NAME = "all-MiniLM-L6-v2"


def create_embeddings(chunks: list[str]):
    """Convert text chunks into embedding vectors."""
    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode(
        chunks,
        show_progress_bar=True,
        convert_to_numpy=True,
    )
    return embeddings


def build_faiss_index(embeddings):
    """Create a FAISS index from embeddings."""
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return index


def save_data(index, chunks):
    """Save the FAISS index and original chunks."""
    faiss.write_index(index, INDEX_PATH)

    with open(CHUNKS_PATH, "wb") as file:
        pickle.dump(chunks, file)


def main():
    print("Loading PDF...")

    text = load_pdf_text(PDF_PATH)

    print(f"Total characters extracted: {len(text)}")

    chunks = chunk_text(text)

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