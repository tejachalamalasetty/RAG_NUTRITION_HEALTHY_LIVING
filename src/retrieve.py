"""
retrieve.py

Step 3 of the RAG pipeline:
Retrieve relevant chunks from the FAISS index.

A similarity threshold is used as a hard gate before
the generation stage.
"""

import pickle
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# ─────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────
INDEX_PATH = "data/nutrition.index"
CHUNKS_PATH = "data/chunks.pkl"

MODEL_NAME = "all-MiniLM-L6-v2"

# Lower FAISS L2 distance means higher similarity (0 = identical vectors).
# This threshold is the "hard gate" from PRD FR5 — anything above this
# distance is considered too dissimilar to be a real match.
SIMILARITY_THRESHOLD = 0.35
MMR_CANDIDATE_MULTIPLIER = 4
MMR_LAMBDA = 0.75
INCLUDE_ADJACENT_CHUNKS = True


# ─────────────────────────────────────────────────────────────
# STARTUP CHECKS + ONE-TIME RESOURCE LOADING
# This block runs once, when this file is first imported — not on
# every call to retrieve() — so the index/model aren't reloaded
# from disk on every single question.
# ─────────────────────────────────────────────────────────────

# Fail early with a clear message if embed_store.py hasn't been run yet,
# instead of letting faiss.read_index() crash with a confusing raw error
if not Path(INDEX_PATH).exists() or not Path(CHUNKS_PATH).exists():
    raise FileNotFoundError(
        "Index or chunks file not found. Run `python embed_store.py` first "
        "to build the index before using retrieve() or rag.py."
    )

index = faiss.read_index(INDEX_PATH)

with open(CHUNKS_PATH, "rb") as file:
    chunks = pickle.load(file)

model = SentenceTransformer(MODEL_NAME)


# ─────────────────────────────────────────────────────────────
# RETRIEVAL FUNCTION
# ─────────────────────────────────────────────────────────────

def retrieve(query: str, top_k: int = 3, debug: bool = False):
    """
    Retrieve the most relevant chunks for a question.
    Only chunks that pass the similarity threshold are returned —
    this is the hard gate that lets the caller (rag.py) skip
    generation entirely when nothing relevant was found.
    """

    # Embed the user's question with the SAME model used to embed the
    # document chunks — this is required for the similarity comparison
    # to be meaningful (see the embeddings theory: mismatched models
    # produce meaningless similarity scores)
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
    )
    faiss.normalize_L2(query_embedding)

    # Ask FAISS for the top_k closest chunks to this query vector.
    # Returns two parallel arrays: distances and their chunk indices.
    candidate_count = min(
        len(chunks),
        max(top_k * MMR_CANDIDATE_MULTIPLIER, top_k),
    )

    scores, indices = index.search(
        query_embedding,
        candidate_count,
    )

    candidates = [
        {
            "position": int(index_position),
            "score": float(score),
            "vector": index.reconstruct(int(index_position)),
        }
        for score, index_position in zip(scores[0], indices[0])
        if index_position >= 0 and score >= SIMILARITY_THRESHOLD
    ]

    selected = []
    while candidates and len(selected) < top_k:
        best_candidate = None
        best_mmr_score = float("-inf")

        for candidate in candidates:
            redundancy = 0.0
            if selected:
                redundancy = max(
                    float(np.dot(candidate["vector"], item["vector"]))
                    for item in selected
                )

            mmr_score = (
                MMR_LAMBDA * candidate["score"]
                - (1 - MMR_LAMBDA) * redundancy
            )
            if mmr_score > best_mmr_score:
                best_candidate = candidate
                best_mmr_score = mmr_score

        selected.append(best_candidate)
        candidates.remove(best_candidate)

    selected_positions = {item["position"] for item in selected}
    adjacent_positions = set()

    if INCLUDE_ADJACENT_CHUNKS:
        for item in selected:
            for neighbor_position in (item["position"] - 1, item["position"] + 1):
                if (
                    neighbor_position < 0
                    or neighbor_position >= len(chunks)
                    or neighbor_position in selected_positions
                    or chunks[neighbor_position]["page"]
                    != chunks[item["position"]]["page"]
                ):
                    continue

                adjacent_positions.add(neighbor_position)
                selected_positions.add(neighbor_position)

    selected_scores = {item["position"]: item["score"] for item in selected}
    selected_positions = [item["position"] for item in selected] + sorted(adjacent_positions)
    scores = np.array(
        [[selected_scores.get(position, SIMILARITY_THRESHOLD) for position in selected_positions]],
        dtype="float32",
    )
    indices = np.array([selected_positions], dtype="int64")

    results = []

    # distances[0] and indices[0] because index.search() supports
    # batched queries — we only sent one query, so we unwrap the
    # single row of results
    for score, index_position in zip(
        scores[0],
        indices[0],
    ):
        # HARD THRESHOLD GATE (PRD FR5):
        # if this chunk isn't close enough, skip it entirely rather
        # than including a weak/irrelevant match in the results
        if score < SIMILARITY_THRESHOLD:
            continue

        # chunks[index_position] is a {"text": ..., "page": ...} dict
        # (this is the new page-aware format from ingest.py)
        chunk_entry = chunks[index_position]

        results.append(
            {
                "chunk": chunk_entry["text"],
                "page": chunk_entry["page"],
                "similarity": (
                    None if index_position in adjacent_positions else float(score)
                ),
                "chunk_id": int(index_position),
            }
        )

    if debug:
        for result in results:
            score = result["similarity"]
            score_text = "adjacent context" if score is None else f"{score:.4f}"
            print(
                f"Page {result['page']}, Chunk {result['chunk_id']}: {score_text}"
            )

    return results


# ─────────────────────────────────────────────────────────────
# MANUAL TEST BLOCK
# Lets you run `python retrieve.py` directly to test retrieval
# in isolation, without involving the LLM generation step.
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    question = input("Enter your question: ")

    results = retrieve(question)

    print("\n--- Retrieved Chunks ---\n")

    if not results:
        # This is what happens when every candidate chunk failed the
        # similarity threshold — i.e. the question is likely out of scope
        print("No relevant information found in the document.")
    else:
        for i, result in enumerate(results, start=1):
            print(f"Result {i}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Page: {result['page']}")
            if result["similarity"] is None:
                print("Retrieved as adjacent context")
            else:
                print(f"Cosine similarity: {result['similarity']:.4f}")
            print(result["chunk"])
            print("\n" + "-" * 80 + "\n")
