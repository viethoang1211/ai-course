"""
Module 02 - Example 1: Extract from Text
==========================================
Extract key fields from unstructured text documents using AI.

Pain Point Solved: "Extracting structured data from unstructured documents is brittle"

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
# STEP 1: Sample unstructured documents
# ============================================================

DOCUMENTS = [
    """From: Sarah Chen <sarah@acme.com>
Subject: PO for Office Supplies

Hi, please process the following purchase order:
Vendor: Office Depot
Items: 50x A4 paper reams ($4.99 each), 20x ballpoint pens ($1.50 each)
Delivery: by December 15, 2024
Total: $279.50
PO Number: PO-2024-0456
Approved by: Mike Johnson, VP Operations""",

    """INCIDENT REPORT
Date of incident: 2024-11-20
Location: Building C, Server Room 3
Reported by: David Kim
Description: UPS unit #4 failed at 03:15 AM causing a 12-minute
power interruption to racks 7-9. Backup generators activated after
45 seconds. No data loss confirmed. Hardware replacement ordered.
Severity: Medium
Status: Under investigation""",
]

EXTRACTION_PROMPT = """Extract all key fields from this document as a structured summary.
Identify: document type, dates, people, amounts, reference numbers, and status.

Document:
{document}
"""

# ============================================================
# STEP 2: Extract fields from text
# ============================================================


def extract_fields(document: str) -> str:
    """Extract structured fields from an unstructured document."""
    messages = [
        {"role": "user", "content": EXTRACTION_PROMPT.format(document=document)},
    ]

    response = get_response(
        mock_file="02-text-extraction/examples/mock_data/01_extract_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Text Extraction Demo")
    print("=" * 60)

    for i, doc in enumerate(DOCUMENTS, 1):
        print(f"\n--- Document #{i} ---")
        print(f"📄 {doc[:80]}...")
        print(f"\n🤖 Extracted fields:")
        result = extract_fields(doc)
        print(result)

    print("\n✅ Module 02 Example 1 complete!")
