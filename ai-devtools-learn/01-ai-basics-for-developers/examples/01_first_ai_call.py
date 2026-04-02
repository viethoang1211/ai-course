"""
Module 01 - Example 1: First AI Call for Developers
=====================================================
Demonstrates the simplest LLM API call in a developer context — asking AI
to explain a piece of code.

Pain Point Solved: "I want to use AI in my dev workflow but don't know where to start"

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
# STEP 1: Define a code snippet to explain
# ============================================================

CODE_SNIPPET = """
def retry(max_attempts=3, delay=1.0, backoff=2.0, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            current_delay = delay
            while attempt < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    if attempt == max_attempts:
                        raise
                    time.sleep(current_delay)
                    current_delay *= backoff
        return wrapper
    return decorator
"""


def ask_ai_to_explain_code(code: str) -> str:
    """Ask the LLM to explain a code snippet."""
    messages = [
        {
            "role": "system",
            "content": "You are a senior software engineer. Explain the given code "
                       "clearly and concisely. Cover what it does, how it works, "
                       "and when you'd use it. Keep it under 200 words.",
        },
        {
            "role": "user",
            "content": f"Explain this Python code:\n\n```python{code}```",
        },
    ]

    response = get_response(
        mock_file="01-ai-basics-for-developers/examples/mock_data/01_first_ai_call_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=600,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 2: Compare with manual approach
# ============================================================

MANUAL_EXPLANATION = [
    "It's a decorator that retries a function",
    "Uses exponential backoff",
    "Catches exceptions up to max_attempts",
]


def compare_approaches(manual_notes: list, ai_explanation: str):
    """Show the difference between reading code yourself and asking AI."""
    print("\n📋 Manual Code Reading (quick scan):")
    print("-" * 50)
    for i, note in enumerate(manual_notes, 1):
        print(f"  {i}. {note}")

    print(f"\n🤖 AI-Generated Explanation:")
    print("-" * 50)
    print(ai_explanation)


# ============================================================
# STEP 3: Show how to ask follow-up questions
# ============================================================

def ask_follow_up(question: str) -> str:
    """Ask a follow-up question about the code."""
    messages = [
        {
            "role": "system",
            "content": "You are a senior software engineer. Answer the developer's "
                       "question concisely in 2-3 sentences.",
        },
        {
            "role": "user",
            "content": question,
        },
    ]

    response = get_response(
        mock_file="01-ai-basics-for-developers/examples/mock_data/01_first_ai_call_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=300,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔧 FIRST AI CALL FOR DEVELOPERS")
    print("=" * 60)

    print(f"\n📝 Code to Explain:")
    print(CODE_SNIPPET)

    print("\n⏳ Asking AI to explain the code...")
    ai_result = ask_ai_to_explain_code(CODE_SNIPPET)

    compare_approaches(MANUAL_EXPLANATION, ai_result)

    print("\n" + "=" * 60)
    print("💡 Key Insight: AI can explain unfamiliar code in seconds,")
    print("   saving you the time of tracing through decorators,")
    print("   closures, and control flow manually.")
    print("=" * 60)
