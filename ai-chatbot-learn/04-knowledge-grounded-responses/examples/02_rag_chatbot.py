"""
Module 04 - Example 2: RAG Chatbot
=====================================
Implement a basic Retrieval-Augmented Generation chatbot that
retrieves relevant document chunks before generating a response.

Pain Point Solved: "Chatbot hallucinates or gives outdated information"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Define a document collection (simulated)
# ============================================================

DOCUMENTS = [
    {
        "id": "doc1",
        "title": "Getting Started Guide",
        "content": "To set up the project, install Python 3.11+, create a virtual environment with 'python -m venv .venv', activate it, and run 'pip install -r requirements.txt'. The main entry point is app.py.",
    },
    {
        "id": "doc2",
        "title": "API Authentication",
        "content": "All API endpoints require Bearer token authentication. Get your token from the /auth/login endpoint with your email and password. Tokens expire after 24 hours. Use the /auth/refresh endpoint to get a new token.",
    },
    {
        "id": "doc3",
        "title": "Error Handling",
        "content": "The API returns standard HTTP status codes. 400 for bad requests, 401 for unauthorized, 403 for forbidden, 404 for not found, 500 for server errors. All error responses include a JSON body with 'error' and 'message' fields.",
    },
    {
        "id": "doc4",
        "title": "Deployment Guide",
        "content": "Deploy using Docker. Build with 'docker build -t myapp .' and run with 'docker run -p 8080:8080 myapp'. For production, use docker-compose with the provided docker-compose.prod.yml file.",
    },
]

# ============================================================
# STEP 2: Simple keyword-based retrieval (no vector DB needed)
# ============================================================


def retrieve_relevant_docs(query: str, top_k: int = 2) -> list[dict]:
    """Retrieve most relevant documents using keyword matching."""
    query_words = set(query.lower().split())
    scored = []
    for doc in DOCUMENTS:
        doc_words = set(doc["content"].lower().split())
        overlap = len(query_words & doc_words)
        scored.append((overlap, doc))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [doc for _, doc in scored[:top_k]]


# ============================================================
# STEP 3: Generate RAG response
# ============================================================

RAG_PROMPT = """Answer the user's question based on the provided documentation.
If the docs don't contain the answer, say so. Always mention which document(s) you referenced.

Documentation:
{context}

User question: {question}"""


def rag_chat(question: str) -> str:
    """RAG chatbot: retrieve relevant docs, then generate grounded response."""
    # Retrieve
    relevant_docs = retrieve_relevant_docs(question)
    context = "\n\n".join(
        f"[{doc['title']}]: {doc['content']}" for doc in relevant_docs
    )

    # Generate
    messages = [
        {"role": "user", "content": RAG_PROMPT.format(context=context, question=question)},
    ]

    response = get_response(
        mock_file="04-knowledge-grounded-responses/examples/mock_data/02_rag_chatbot_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=400,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("RAG Chatbot Demo")
    print("=" * 60)

    questions = [
        "How do I set up the project?",
        "How does API authentication work?",
        "How do I deploy this to production?",
    ]

    for q in questions:
        print(f"\n👤 User: {q}")
        docs = retrieve_relevant_docs(q)
        print(f"   📄 Retrieved: {[d['title'] for d in docs]}")
        answer = rag_chat(q)
        print(f"🤖 Bot:  {answer}")

    print("\n✅ Module 04 Example 2 complete!")
    print("💡 The RAG pattern: Retrieve → Augment prompt → Generate grounded answer")
