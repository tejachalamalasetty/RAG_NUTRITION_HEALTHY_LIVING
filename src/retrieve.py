"""
retrieve.py

Step 3 of the RAG pipeline:
Retrieve relevant chunks from the FAISS index.

A similarity threshold is used as a hard gate before
the generation stage.
"""

import pickle

import faiss
from sentence_transformers import SentenceTransformer


INDEX_PATH = "data/nutrition.index"
CHUNKS_PATH = "data/chunks.pkl"

MODEL_NAME = "all-MiniLM-L6-v2"

# Lower FAISS L2 distance means higher similarity.
SIMILARITY_THRESHOLD = 1.4


# Load resources once when this module is imported.
index = faiss.read_index(INDEX_PATH)

with open(CHUNKS_PATH, "rb") as file:
    chunks = pickle.load(file)

model = SentenceTransformer(MODEL_NAME)


def retrieve(query: str, top_k: int = 3):
    """
    Retrieve the most relevant chunks for a question.

    Only chunks that pass the similarity threshold
    are returned.
    """

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
    )

    distances, indices = index.search(
        query_embedding,
        top_k,
    )

    results = []

    for distance, index_position in zip(
        distances[0],
        indices[0],
    ):
        # Hard threshold gate.
        if distance > SIMILARITY_THRESHOLD:
            continue

        results.append(
            {
                "chunk": chunks[index_position],
                "distance": float(distance),
                "chunk_id": int(index_position),
            }
        )

    return results


if __name__ == "__main__":
    question = input("Enter your question: ")

    results = retrieve(question)

    print("\n--- Retrieved Chunks ---\n")

    if not results:
        print("No relevant information found in the document.")

    else:
        for i, result in enumerate(results, start=1):
            print(f"Result {i}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Distance: {result['distance']:.4f}")
            print(result["chunk"])

            print("\n" + "-" * 80 + "\n")