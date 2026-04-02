"""
Module 01 - Example 1: Simple Chatbot
======================================
Build a basic chatbot that takes user input and generates a response.
Demonstrates the fundamental pattern: system prompt + user input → LLM → response.

Pain Point Solved: "I want to build a chatbot but don't know the basics"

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
# STEP 1: Define the chatbot's system prompt
# ============================================================

SYSTEM_PROMPT = """You are a helpful customer support assistant for a software company.
You answer questions about our products, pricing, and technical issues.
Keep responses concise and friendly. If you don't know something, say so."""

# ============================================================
# STEP 2: Create a function that sends messages to the LLM
# ============================================================


def chat(user_message: str) -> str:
    """Send a message to the chatbot and get a response."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]

    response = get_response(
        mock_file="01-your-first-chatbot/examples/mock_data/01_simple_chatbot_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Simple Chatbot Demo")
    print("=" * 60)

    # Demo with sample questions
    questions = [
        "What products do you offer?",
        "How much does the Pro plan cost?",
        "My app keeps crashing after the latest update.",
    ]

    for q in questions:
        print(f"\n👤 User: {q}")
        answer = chat(q)
        print(f"🤖 Bot:  {answer}")

    print("\n✅ Module 01 Example 1 complete!")
