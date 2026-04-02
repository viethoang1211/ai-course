"""
Module 05 - Example 1: Data Cleaner
=====================================
Use AI to clean messy, inconsistent data fields.

Pain Point Solved: "Messy data requires custom rules for every format"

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
# STEP 1: Sample messy data
# ============================================================

MESSY_RECORDS = [
    {"name": "john DOE", "email": "JOHN.DOE@Gmail.COM", "phone": "(555) 123-4567", "date": "Jan 5th, 2024"},
    {"name": "Sarah   Chen", "email": "sarah.chen@techcorp.com", "phone": "555.234.5678", "date": "2024/02/15"},
    {"name": "mike JOHNSON jr.", "email": "Mike_J@OUTLOOK.com", "phone": "5553456789", "date": "March 3, 24"},
]

CLEAN_PROMPT = """Clean and normalize this data record. For each field:
- name: Title Case, remove extra spaces
- email: lowercase
- phone: format as (XXX) XXX-XXXX
- date: format as YYYY-MM-DD

Return JSON with the cleaned fields.

Record: {record}
"""

# ============================================================
# STEP 2: Clean records
# ============================================================


def clean_record(record: dict) -> dict:
    """Clean a single data record using AI."""
    messages = [
        {
            "role": "user",
            "content": CLEAN_PROMPT.format(record=json.dumps(record)),
        },
    ]

    response = get_response(
        mock_file="05-data-cleaning/examples/mock_data/01_data_cleaner_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=200,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return record  # Return original if cleaning fails


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Data Cleaner Demo")
    print("=" * 60)

    for i, record in enumerate(MESSY_RECORDS, 1):
        print(f"\n--- Record #{i} ---")
        print(f"❌ Messy:   {json.dumps(record)}")
        cleaned = clean_record(record)
        print(f"✅ Cleaned: {json.dumps(cleaned)}")

    print(f"\n📊 Cleaned {len(MESSY_RECORDS)} records")
    print("✅ Module 05 Example 1 complete!")
