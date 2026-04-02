"""
Module 01 - Example 1: First AI Call for QA
============================================
Demonstrates the simplest LLM API call in a QA context — asking AI
to generate test ideas for a login feature.

Pain Point Solved: "I hear about AI but don't know how to use it in QA"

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
# STEP 1: Define a simple QA question
# ============================================================

FEATURE_DESCRIPTION = """
Feature: User Login
- Users can log in with email and password
- After 5 failed attempts, the account is locked for 30 minutes
- Passwords must be at least 8 characters with one uppercase and one number
- Users can reset their password via email link
"""


def ask_ai_for_test_ideas(feature: str) -> str:
    """Ask the LLM to suggest test ideas for a feature."""
    messages = [
        {
            "role": "system",
            "content": "You are a senior QA engineer. Given a feature description, "
                       "suggest 5 key test scenarios. Be concise and practical.",
        },
        {
            "role": "user",
            "content": f"Suggest test scenarios for this feature:\n\n{feature}",
        },
    ]

    response = get_response(
        mock_file="01-ai-basics-for-testers/examples/mock_data/01_first_ai_call_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=600,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 2: Compare with manual brainstorming
# ============================================================

MANUAL_TEST_IDEAS = [
    "Valid login with correct credentials",
    "Invalid login with wrong password",
    "Account lockout after 5 attempts",
]


def compare_approaches(manual_ideas: list, ai_ideas: str):
    """Show the difference between manual brainstorming and AI assistance."""
    print("\n📋 Manual Brainstorming (what most testers start with):")
    print("-" * 50)
    for i, idea in enumerate(manual_ideas, 1):
        print(f"  {i}. {idea}")

    print(f"\n🤖 AI-Generated Test Ideas:")
    print("-" * 50)
    print(ai_ideas)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🧪 FIRST AI CALL FOR QA")
    print("=" * 60)

    print(f"\n📝 Feature Description:")
    print(FEATURE_DESCRIPTION)

    print("\n⏳ Asking AI for test ideas...")
    ai_result = ask_ai_for_test_ideas(FEATURE_DESCRIPTION)

    compare_approaches(MANUAL_TEST_IDEAS, ai_result)

    print("\n" + "=" * 60)
    print("💡 Key Insight: AI suggests edge cases you might not think of")
    print("   immediately — password reset expiry, concurrent logins,")
    print("   SQL injection in email field, etc.")
    print("=" * 60)
