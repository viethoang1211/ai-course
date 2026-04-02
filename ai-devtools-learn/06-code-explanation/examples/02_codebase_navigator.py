"""
Module 06 - Example 2: Codebase Navigator
==========================================
Use AI to navigate and understand an unfamiliar codebase by
asking questions about architecture and data flow.

Pain Point Solved: "Understanding unfamiliar codebases takes too long"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Simulated codebase structure
# ============================================================

CODEBASE_CONTEXT = """
Project: E-commerce Platform (Python/Flask)

Directory structure:
src/
├── api/            # REST endpoints (Flask blueprints)
├── models/         # SQLAlchemy models
├── services/       # Business logic layer
├── repositories/   # Data access layer
├── middleware/      # Auth, logging, rate limiting
├── events/         # Event bus for async operations
└── config/         # Settings and environment config

Key patterns:
- Repository pattern for data access
- Service layer for business logic
- Event-driven for notifications and async tasks
- JWT authentication via middleware
"""

NAVIGATE_PROMPT = """You are helping a developer navigate this codebase.
Given the project context below, answer their question clearly.

{context}

Question: {question}

Provide a clear, actionable answer. Reference specific directories/files."""


def ask_about_codebase(question: str) -> str:
    messages = [{"role": "user", "content": NAVIGATE_PROMPT.format(
        context=CODEBASE_CONTEXT, question=question
    )}]
    response = get_response(
        mock_file="06-code-explanation/examples/mock_data/02_codebase_navigator_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=800,
        ),
    )
    return get_mock_content(response)


QUESTIONS = [
    "Where would I add a new API endpoint for user preferences?",
    "How does a request flow from the API to the database?",
]

if __name__ == "__main__":
    print("=" * 60)
    print("🧭 CODEBASE NAVIGATOR")
    print("=" * 60)
    print(f"\n📁 Project context loaded")
    for q in QUESTIONS:
        print(f"\n❓ {q}")
        print("⏳ ...")
        result = ask_about_codebase(q)
        print(f"🤖 {result}")
        print("-" * 40)
    print("=" * 60)
