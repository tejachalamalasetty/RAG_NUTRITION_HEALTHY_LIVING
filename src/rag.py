"""
rag.py

Step 4 of the RAG pipeline:
Retrieve relevant context and generate a grounded answer using Groq.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

from retrieve import retrieve


# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")


# Groq provides an OpenAI-compatible API.
client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)


# Fixed fallback required by the PRD
NOT_FOUND_MESSAGE = (
    "I couldn't find that information in the provided document."
)


def generate_answer(question: str, top_k: int = 3) -> str:
    """
    Retrieve relevant chunks and generate a grounded answer.

    Groq is only called when at least one chunk passes
    the similarity threshold.
    """

    # ---------------------------------------------------------
    # 1. Retrieve relevant chunks
    # ---------------------------------------------------------

    results = retrieve(question, top_k=top_k)

    # ---------------------------------------------------------
    # 2. Hard retrieval gate
    # ---------------------------------------------------------

    if not results:
        return NOT_FOUND_MESSAGE

    # ---------------------------------------------------------
    # 3. Build context
    # ---------------------------------------------------------

    context_parts = []

    for result in results:
        context_parts.append(
            f"[Source Chunk {result['chunk_id']}]\n"
            f"{result['chunk']}"
        )

    context = "\n\n".join(context_parts)

    # ---------------------------------------------------------
    # 4. Strict grounding prompt
    # ---------------------------------------------------------

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question ONLY using the information
contained in the provided context.

STRICT RULES:

1. Do not use outside knowledge.
2. Do not invent facts.
3. Do not make assumptions that are not supported by the context.
4. Every factual claim must be supported by the context.
5. If the context does not contain enough information to answer
   the question, say:
   "{NOT_FOUND_MESSAGE}"
6. Keep the answer concise and directly relevant.
7. Do not include source citations in your response.
   The application will add them separately.

Context:

{context}

User question:

{question}

Answer:
"""

    # ---------------------------------------------------------
    # 5. Generate grounded answer
    # ---------------------------------------------------------

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )

    answer = (response.choices[0].message.content or "").strip()

    # ---------------------------------------------------------
    # 6. Add deterministic source citations
    # ---------------------------------------------------------

    source_ids = [
        result["chunk_id"]
        for result in results
    ]

    sources = "\n".join(
        f"- Chunk {chunk_id}"
        for chunk_id in source_ids
    )

    final_answer = (
        f"{answer}\n\n"
        f"Sources:\n"
        f"{sources}"
    )

    return final_answer


if __name__ == "__main__":
    question = input("Enter your question: ")

    answer = generate_answer(question)

    print("\n--- Answer ---\n")
    print(answer)
