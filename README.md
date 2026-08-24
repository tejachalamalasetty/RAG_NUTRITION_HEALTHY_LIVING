# Nutrition & Healthy Living RAG

A document-grounded Retrieval-Augmented Generation (RAG) system that answers questions using a provided Nutrition & Healthy Living PDF.

The system retrieves relevant passages from the document using semantic search and FAISS, then uses a Groq-hosted language model to generate a concise answer grounded only in the retrieved document context.

If the requested information cannot be found in the document, the system returns a fixed fallback response instead of generating an answer from outside knowledge.

---

## Features

- PDF text extraction
- Recursive token-based overlapping chunking
- Local sentence-transformer embeddings
- FAISS cosine-similarity search
- Top-k document retrieval
- Similarity threshold for retrieval gating
- Groq-based grounded answer generation
- Source chunk citations
- Out-of-scope question rejection
- Fixed fallback response when information is unavailable
- CLI-based question answering
- Evaluation set covering direct, inferential, and out-of-scope questions

---

## Architecture

```text
Nutrition PDF
     |
     v
   ingest.py
     |
     v
Text Chunks
     |
     v
embed_store.py
     |
     +----------------------+
     |                      |
     v                      v
Embeddings              chunks.pkl
     |
     v
FAISS Index
     |
     v
retrieve.py
     |
     v
Similarity Threshold
     |
     +--------------------------+
     |                          |
 Relevant                   Not Relevant
     |                          |
     v                          v
   Groq                   Fixed Fallback
     |
     v
Grounded Answer
     |
     v
Source Chunk IDs

```

## Configuration

Create a Groq API key and add it to your local `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

The answer-generation model defaults to `llama-3.3-70b-versatile`. To select a
different Groq model, optionally add `GROQ_MODEL=your_model_name` to `.env`.
