"""
Module 03 - Example 2: Schema Validation
==========================================
Validate AI output against a defined schema for reliability.

Pain Point Solved: "AI outputs are unpredictable text — hard to use programmatically"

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
# STEP 1: Define expected schema
# ============================================================

EXPECTED_SCHEMA = {
    "required_fields": ["name", "email", "company", "role", "department"],
    "field_types": {
        "name": str,
        "email": str,
        "company": str,
        "role": str,
        "department": str,
    },
}

BUSINESS_CARD_TEXT = """
Sarah Chen
Senior Product Manager
Cloud Platform Division
TechCorp International
sarah.chen@techcorp.com
+1 (555) 234-5678
San Francisco, CA
"""

EXTRACT_PROMPT = """Extract contact information from this business card.
Return ONLY valid JSON with these exact fields:
- name (string)
- email (string)
- company (string)
- role (string)
- department (string)

Business card text: "{text}"
"""

# ============================================================
# STEP 2: Extract and validate
# ============================================================


def validate_output(data: dict, schema: dict) -> list[str]:
    """Validate extracted data against expected schema."""
    errors = []
    for field in schema["required_fields"]:
        if field not in data:
            errors.append(f"Missing required field: {field}")
        elif not isinstance(data[field], schema["field_types"][field]):
            errors.append(f"Wrong type for {field}: expected {schema['field_types'][field].__name__}")
        elif not data[field].strip():
            errors.append(f"Empty value for required field: {field}")
    return errors


def extract_contact(text: str) -> dict:
    """Extract and validate contact information."""
    messages = [
        {"role": "user", "content": EXTRACT_PROMPT.format(text=text)},
    ]

    response = get_response(
        mock_file="03-structured-output/examples/mock_data/02_schema_validation_response.json",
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
        data = json.loads(content)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON", "raw": content}

    # Validate against schema
    errors = validate_output(data, EXPECTED_SCHEMA)
    if errors:
        data["_validation_errors"] = errors

    return data


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Schema Validation Demo")
    print("=" * 60)

    print("\n📇 Business card text:")
    print(BUSINESS_CARD_TEXT.strip())

    result = extract_contact(BUSINESS_CARD_TEXT)

    print("\n🤖 Extracted data:")
    print(json.dumps(result, indent=2))

    errors = result.get("_validation_errors", [])
    if errors:
        print(f"\n⚠️  Validation errors: {errors}")
    else:
        print("\n✅ All fields valid!")

    print("\n✅ Module 03 Example 2 complete!")
