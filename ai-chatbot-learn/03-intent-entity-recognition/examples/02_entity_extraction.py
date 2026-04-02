"""
Module 03 - Example 2: Entity Extraction
==========================================
Extract structured entities (dates, locations, names, amounts)
from natural language user messages.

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
# STEP 1: Define entity extraction prompt
# ============================================================

EXTRACTION_PROMPT = """Extract all entities from the user message.
Return valid JSON with these fields (use null if not found):

{{
    "person_names": ["list of names"],
    "locations": ["list of places"],
    "dates": ["list of dates/times"],
    "amounts": ["list of monetary amounts or quantities"],
    "organizations": ["list of company/org names"]
}}

User message: "{message}"
"""

# ============================================================
# STEP 2: Extract entities from text
# ============================================================


def extract_entities(user_message: str) -> dict:
    """Extract structured entities from a natural language message."""
    messages = [
        {
            "role": "user",
            "content": EXTRACTION_PROMPT.format(message=user_message),
        },
    ]

    response = get_response(
        mock_file="03-intent-entity-recognition/examples/mock_data/02_entity_extraction_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=300,
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"error": "Failed to parse entities"}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Entity Extraction Demo")
    print("=" * 60)

    test_messages = [
        "Book a meeting with Sarah and John at Google HQ next Tuesday at 3pm",
        "Transfer $500 to Alice's account at Bank of America by December 1st",
        "I need 3 tickets from New York to London for next Friday",
    ]

    for msg in test_messages:
        print(f"\n📝 \"{msg}\"")
        entities = extract_entities(msg)
        print("   Extracted entities:")
        for key, values in entities.items():
            if values and key != "error":
                print(f"   • {key}: {values}")

    print("\n✅ Module 03 Example 2 complete!")
