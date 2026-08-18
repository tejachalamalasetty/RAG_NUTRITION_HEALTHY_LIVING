"""
rag.py

Step 4 of the RAG pipeline:
Retrieve relevant context and generate a grounded answer using Groq.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

from retrieve import retrieve


load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
)

NOT_FOUND_MESSAGE = "I couldn't find that information in the provided document."


def generate_answer(question: str, top_k: int = 3):
    """
    Retrieve relevant chunks and generate a grounded answer.
    Returns a tuple: (final_answer, context)
    """

    results = retrieve(question, top_k=top_k)

    if not results:
        return NOT_FOUND_MESSAGE, ""

    context_parts = []
    for result in results:
        context_parts.append(
            "[Page " + str(result["page"]) + ", Chunk " + str(result["chunk_id"]) + "]\n" + result["chunk"]
        )
    context = "\n\n".join(context_parts)

    rules = (
        "STRICT RULES:\n"
        "1. Do not use outside knowledge.\n"
        "2. Do not invent facts.\n"
        "3. Do not make assumptions that are not supported by the context.\n"
        "4. Every factual claim must be supported by the context.\n"
        "5. If the context does not contain enough information to answer the question, say:\n"
        '   "' + NOT_FOUND_MESSAGE + '"\n'
        "6. Keep the answer concise and directly relevant.\n"
        "7. Do not include source citations in your response. The application will add them separately.\n"
    )

    prompt = (
        "You are a document question-answering assistant.\n\n"
        "Answer the user's question ONLY using the information contained in the provided context.\n\n"
        + rules +
        "\nContext:\n\n" + context +
        "\n\nUser question:\n\n" + question +
        "\n\nAnswer:\n"
    )

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )

    answer = (response.choices[0].message.content or "").strip()

    seen_pages = []
    for result in results:
        if result["page"] not in seen_pages:
            seen_pages.append(result["page"])

    sources = "\n".join("- Page " + str(page) for page in seen_pages)

    final_answer = answer + "\n\nSources:\n" + sources

    return final_answer, context


def check_groundedness(question: str, answer: str, context: str) -> str:
    """
    Optional PRD Section 8 check: asks the LLM to verify whether the
    generated answer is actually supported by the retrieved context.
    """
    check_prompt = (
        "You are a strict fact-checker. Given a QUESTION, an ANSWER, and the CONTEXT "
        "the answer was supposed to be based on, determine whether every factual claim "
        "in the ANSWER is actually supported by the CONTEXT.\n\n"
        "Respond in exactly this format:\n"
        "VERDICT: GROUNDED or NOT GROUNDED\n"
        "REASON: <one short sentence explaining why>\n\n"
        "CONTEXT:\n" + context +
        "\n\nQUESTION:\n" + question +
        "\n\nANSWER:\n" + answer
    )

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": check_prompt}],
        temperature=0.0,
    )

    return (response.choices[0].message.content or "").strip()


if __name__ == "__main__":
    question = input("Enter your question: ")
    answer, context = generate_answer(question)
    print("\n--- Answer ---\n")
    print(answer)