"""
Module 01 - Example 2: AI as a Development Assistant
======================================================
Shows how to use AI as an interactive assistant that answers
developer-specific questions — suggesting code improvements,
explaining architecture patterns, and reviewing snippets.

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
# STEP 1: Define a dev assistant with a system prompt
# ============================================================

DEV_SYSTEM_PROMPT = """You are an expert software development assistant. You help developers by:
- Reviewing code snippets and suggesting improvements
- Explaining design patterns and architecture decisions
- Suggesting better approaches for common problems
- Identifying potential bugs and security issues

Be practical and concise. Focus on actionable advice. When suggesting
code changes, explain why the change is an improvement."""


def ask_dev_assistant(question: str, mock_file: str) -> str:
    """Send a question to the dev assistant and get a response."""
    messages = [
        {"role": "system", "content": DEV_SYSTEM_PROMPT},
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
# STEP 2: Demonstrate different developer scenarios
# ============================================================

DEV_SCENARIOS = [
    {
        "title": "Code Improvement Suggestion",
        "question": (
            "Review this Python function and suggest improvements:\n\n"
            "```python\n"
            "def get_users(db, status, sort):\n"
            "    users = []\n"
            "    result = db.execute('SELECT * FROM users WHERE status = \"' + status + '\"')\n"
            "    for row in result:\n"
            "        user = {}\n"
            "        user['name'] = row[0]\n"
            "        user['email'] = row[1]\n"
            "        user['status'] = row[2]\n"
            "        users.append(user)\n"
            "    if sort == 'name':\n"
            "        users.sort(key=lambda x: x['name'])\n"
            "    return users\n"
            "```"
        ),
        "mock_file": "01-ai-basics-for-developers/examples/mock_data/02_ai_as_dev_assistant_response.json",
    },
    {
        "title": "Architecture Advice",
        "question": (
            "I'm building a REST API that needs to send email notifications "
            "after certain actions (user signup, password reset, order confirmation). "
            "Should I send emails synchronously in the request handler or use "
            "a message queue? The API currently handles about 500 requests/minute. "
            "Keep the recommendation brief."
        ),
        "mock_file": "01-ai-basics-for-developers/examples/mock_data/02_ai_as_dev_assistant_response.json",
    },
    {
        "title": "Debug Assistance",
        "question": (
            "My Python script is crashing with 'RecursionError: maximum recursion "
            "depth exceeded' when processing a nested JSON config file. The JSON "
            "can be up to 50 levels deep. What are the common causes and how "
            "should I fix it?"
        ),
        "mock_file": "01-ai-basics-for-developers/examples/mock_data/02_ai_as_dev_assistant_response.json",
    },
]


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🤖 AI AS A DEVELOPMENT ASSISTANT")
    print("=" * 60)

    for i, scenario in enumerate(DEV_SCENARIOS, 1):
        print(f"\n{'─' * 60}")
        print(f"📋 Scenario {i}: {scenario['title']}")
        print(f"{'─' * 60}")

        print(f"\n❓ Question:")
        print(f"   {scenario['question'][:80]}...")

        print(f"\n⏳ Asking dev assistant...")
        answer = ask_dev_assistant(scenario["question"], scenario["mock_file"])

        print(f"\n🤖 Assistant Response:")
        print(answer)

    print("\n" + "=" * 60)
    print("💡 Key Insight: A well-crafted system prompt turns a general")
    print("   AI into a specialized dev assistant. The same LLM can review")
    print("   code, advise on architecture, and help debug issues.")
    print("=" * 60)
