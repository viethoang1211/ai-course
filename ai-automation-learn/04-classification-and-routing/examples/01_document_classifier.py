"""
Module 04 - Example 1: Document Classifier
=============================================
Classify documents into predefined categories using AI.

Pain Point Solved: "Manually categorizing and routing data doesn't scale"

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
# STEP 1: Define categories and sample documents
# ============================================================

CATEGORIES = ["invoice", "contract", "support_ticket", "meeting_notes", "report"]

DOCUMENTS = [
    "INVOICE #4567 from Acme Corp. Total due: $2,340.00. Payment terms: Net 30.",
    "This Service Level Agreement between Company A and Company B establishes the terms of cloud hosting services effective January 1, 2025.",
    "Ticket #891: User reports login page returns 500 error intermittently since yesterday's deployment.",
    "Team standup notes: Sprint 24 progress — auth module 80% complete, API docs started.",
]

CLASSIFY_PROMPT = """Classify this document into exactly one category.

Categories: {categories}

Return JSON: {{"category": "<category>", "confidence": <0.0-1.0>, "reasoning": "<brief>"}}

Document: "{document}"
"""

# ============================================================
# STEP 2: Classify documents
# ============================================================


def classify_document(document: str) -> dict:
    """Classify a document into a predefined category."""
    messages = [
        {
            "role": "user",
            "content": CLASSIFY_PROMPT.format(
                categories=", ".join(CATEGORIES), document=document
            ),
        },
    ]

    response = get_response(
        mock_file="04-classification-and-routing/examples/mock_data/01_classifier_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=150,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"category": "unknown", "confidence": 0.0}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Document Classifier Demo")
    print("=" * 60)

    for i, doc in enumerate(DOCUMENTS, 1):
        result = classify_document(doc)
        confidence = result.get("confidence", 0)
        emoji = "✅" if confidence > 0.8 else "⚠️"
        print(f"\n{emoji} Document #{i}: \"{doc[:60]}...\"")
        print(f"   Category: {result.get('category')} ({confidence:.0%})")
        print(f"   Reason: {result.get('reasoning', '')}")

    print(f"\n📊 Classified {len(DOCUMENTS)} documents")
    print("✅ Module 04 Example 1 complete!")
