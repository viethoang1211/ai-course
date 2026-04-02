"""
Module 01 - Example 2: AI as a Testing Assistant
=================================================
Shows how to use AI as an interactive assistant that answers
QA-specific questions — reviewing test plans, suggesting improvements,
and explaining testing concepts.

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
# STEP 1: Define a QA assistant with a system prompt
# ============================================================

QA_SYSTEM_PROMPT = """You are an expert QA assistant. You help testers by:
- Reviewing test plans and suggesting improvements
- Identifying missing test coverage areas
- Explaining testing methodologies
- Suggesting edge cases and boundary conditions

Be practical and concise. Focus on actionable advice."""


def ask_qa_assistant(question: str, mock_file: str) -> str:
    """Send a question to the QA assistant and get a response."""
    messages = [
        {"role": "system", "content": QA_SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    response = get_response(
        mock_file=mock_file,
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=800,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 2: Demonstrate different QA scenarios
# ============================================================

QA_SCENARIOS = [
    {
        "title": "Review a Test Plan",
        "question": (
            "Review this test plan for an e-commerce checkout:\n\n"
            "1. Add item to cart\n"
            "2. Enter shipping address\n"
            "3. Enter payment info\n"
            "4. Click 'Place Order'\n"
            "5. Verify order confirmation page\n\n"
            "What's missing?"
        ),
        "mock_file": "01-ai-basics-for-testers/examples/mock_data/02_ai_as_testing_assistant_response.json",
    },
    {
        "title": "Explain a Testing Concept",
        "question": (
            "Explain boundary value analysis with a concrete example "
            "from a banking application. Keep it under 100 words."
        ),
        "mock_file": "01-ai-basics-for-testers/examples/mock_data/02_ai_as_testing_assistant_explain_response.json",
    },
    {
        "title": "Suggest Edge Cases",
        "question": (
            "I'm testing a file upload feature that accepts PDF files up to 10MB. "
            "What edge cases should I test?"
        ),
        "mock_file": "01-ai-basics-for-testers/examples/mock_data/02_ai_as_testing_assistant_edge_cases_response.json",
    },
]


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🤖 AI AS A TESTING ASSISTANT")
    print("=" * 60)

    for i, scenario in enumerate(QA_SCENARIOS, 1):
        print(f"\n{'─' * 60}")
        print(f"📋 Scenario {i}: {scenario['title']}")
        print(f"{'─' * 60}")

        print(f"\n❓ Question:")
        print(f"   {scenario['question'][:80]}...")

        print(f"\n⏳ Asking QA assistant...")
        answer = ask_qa_assistant(scenario["question"], scenario["mock_file"])

        print(f"\n🤖 Assistant Response:")
        print(answer)

    print("\n" + "=" * 60)
    print("💡 Key Insight: A well-crafted system prompt turns a general")
    print("   AI into a specialized QA assistant. The same LLM can review")
    print("   plans, explain concepts, and suggest edge cases.")
    print("=" * 60)
