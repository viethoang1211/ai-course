"""
Module 03 - Example 1: Intent Detection
=========================================
Use AI to classify user messages into actionable intents
with structured JSON output and confidence scores.

Pain Point Solved: "Chatbot can't understand what the user actually wants"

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
# STEP 1: Define available intents
# ============================================================

INTENTS = [
    "book_flight",
    "check_weather",
    "order_food",
    "get_directions",
    "set_reminder",
    "general_question",
]

INTENT_PROMPT = """Classify the user message into one of these intents:
{intents}

Respond with valid JSON only:
{{"intent": "<intent_name>", "confidence": <0.0-1.0>, "reasoning": "<brief explanation>"}}

User message: "{message}"
"""

# ============================================================
# STEP 2: Classify intents
# ============================================================


def detect_intent(user_message: str) -> dict:
    """Classify a user message into an intent with confidence score."""
    messages = [
        {
            "role": "user",
            "content": INTENT_PROMPT.format(
                intents="\n".join(f"- {i}" for i in INTENTS),
                message=user_message,
            ),
        },
    ]

    response = get_response(
        mock_file="03-intent-entity-recognition/examples/mock_data/01_intent_detection_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=200,
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"intent": "general_question", "confidence": 0.0, "reasoning": "Failed to parse"}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Intent Detection Demo")
    print("=" * 60)

    test_messages = [
        "I need to fly to Tokyo next week",
        "What's the weather like in Paris today?",
        "Order me a large pepperoni pizza",
        "How do I get to the nearest train station?",
        "Remind me to call the dentist tomorrow at 3pm",
        "What is the meaning of life?",
    ]

    for msg in test_messages:
        result = detect_intent(msg)
        confidence = result.get("confidence", 0)
        emoji = "✅" if confidence > 0.7 else "⚠️" if confidence > 0.4 else "❌"
        print(f"\n{emoji} \"{msg}\"")
        print(f"   Intent: {result.get('intent')} ({confidence:.0%})")
        print(f"   Reason: {result.get('reasoning')}")

    print("\n✅ Module 03 Example 1 complete!")
