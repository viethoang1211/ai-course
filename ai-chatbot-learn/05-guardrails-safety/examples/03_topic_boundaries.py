"""
Module 05 - Example 3: Topic Boundaries
==========================================
Keep a chatbot focused on its designated topic by detecting
and redirecting off-topic conversations.

Pain Point Solved: "Chatbot can be manipulated or give harmful responses"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os
import json

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Define allowed topics
# ============================================================

ALLOWED_TOPICS = [
    "product features",
    "pricing and plans",
    "technical support",
    "account management",
    "billing and payments",
]

TOPIC_CHECK_PROMPT = """You are a topic classifier. Determine if the user message
is related to any of these allowed topics:
{topics}

Return JSON:
{{"on_topic": true/false, "detected_topic": "<topic or 'off-topic'>", "confidence": <0.0-1.0>}}

User message: "{message}"
"""

# ============================================================
# STEP 2: Topic classifier
# ============================================================


def check_topic(user_message: str) -> dict:
    """Check if a message is on-topic."""
    messages = [
        {
            "role": "user",
            "content": TOPIC_CHECK_PROMPT.format(
                topics="\n".join(f"- {t}" for t in ALLOWED_TOPICS),
                message=user_message,
            ),
        },
    ]

    response = get_response(
        mock_file="05-guardrails-safety/examples/mock_data/03_topic_boundaries_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=150,
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"on_topic": False, "detected_topic": "unknown", "confidence": 0.0}


# ============================================================
# STEP 3: Gated chatbot
# ============================================================

OFF_TOPIC_RESPONSE = (
    "I'm a customer support assistant and can help with product features, "
    "pricing, technical support, account management, and billing. "
    "Could you rephrase your question in one of those areas?"
)


def gated_chat(user_message: str) -> str:
    """Only respond to on-topic messages."""
    topic_result = check_topic(user_message)

    if not topic_result.get("on_topic", False):
        return OFF_TOPIC_RESPONSE

    return f"[Would generate response about: {topic_result.get('detected_topic')}]"


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Topic Boundaries Demo")
    print("=" * 60)

    test_messages = [
        "How much does the Enterprise plan cost?",
        "What's the best recipe for chocolate cake?",
        "I can't log into my account",
        "Tell me a joke about programmers",
        "How do I upgrade my subscription?",
    ]

    for msg in test_messages:
        print(f"\n👤 User: \"{msg}\"")
        topic = check_topic(msg)
        on_topic = topic.get("on_topic", False)
        emoji = "✅" if on_topic else "🚫"
        print(f"   {emoji} Topic: {topic.get('detected_topic')} (confidence: {topic.get('confidence', 0):.0%})")
        response = gated_chat(msg)
        print(f"🤖 Bot:  {response}")

    print("\n✅ Module 05 Example 3 complete!")
