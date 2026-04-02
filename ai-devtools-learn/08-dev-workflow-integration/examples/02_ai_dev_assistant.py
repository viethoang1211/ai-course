"""
Module 08 - Example 2: AI Dev Assistant
========================================
A full AI development assistant that combines code review,
explanation, debugging, and documentation capabilities.

Pain Point Solved: "Individual AI dev tools don't compose into a smooth workflow"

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
# STEP 1: Multi-capability assistant
# ============================================================

ASSISTANT_SYSTEM = """You are an AI development assistant. You help with:
- Code review and quality feedback
- Explaining unfamiliar code
- Debugging errors
- Generating documentation
- Suggesting improvements

Be concise and practical. Focus on actionable advice."""


def ask_assistant(question: str) -> str:
    messages = [
        {"role": "system", "content": ASSISTANT_SYSTEM},
        {"role": "user", "content": question},
    ]
    response = get_response(
        mock_file="08-dev-workflow-integration/examples/mock_data/02_ai_dev_assistant_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=800,
        ),
    )
    return get_mock_content(response)


DEMO_QUESTIONS = [
    "I have a Flask app that's getting slow. The main endpoint queries the database "
    "3 times per request. How should I optimize this?",
]


if __name__ == "__main__":
    print("=" * 60)
    print("🤖 AI DEV ASSISTANT")
    print("=" * 60)
    for q in DEMO_QUESTIONS:
        print(f"\n❓ {q}")
        print("\n⏳ Thinking...")
        result = ask_assistant(q)
        print(f"\n🤖 {result}")
    print("\n" + "=" * 60)
    print("💡 A unified assistant combines all AI dev tools into one")
    print("   conversational interface for your daily workflow.")
    print("=" * 60)
