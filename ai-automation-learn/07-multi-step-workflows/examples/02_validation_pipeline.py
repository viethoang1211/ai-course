"""
Module 07 - Example 2: Validation Pipeline
=============================================
Build a pipeline with validation between stages.

Pain Point Solved: "Single AI calls can't handle complex multi-step processes"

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
# STEP 1: Input data
# ============================================================

RAW_RECORD = "John Doe, john@example.com, 555-1234, Nov 15 2024, $1,299.99, laptop"

# ============================================================
# STEP 2: Pipeline with validation
# ============================================================


def step_parse(raw: str) -> dict:
    """Step 1: Parse raw record into structured data."""
    messages = [
        {"role": "user", "content": f"Parse this record into JSON with fields: name, email, phone, date, amount, product.\n\nRecord: \"{raw}\""},
    ]
    response = get_response(
        mock_file="07-multi-step-workflows/examples/mock_data/02_validate_parse_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.1, max_tokens=200,
            response_format={"type": "json_object"},
        ),
    )
    content = get_mock_content(response)
    return json.loads(content)


def validate_parsed(data: dict) -> tuple[bool, list[str]]:
    """Validate parsed data between stages."""
    errors = []
    required = ["name", "email", "amount", "product"]
    for field in required:
        if field not in data or not data[field]:
            errors.append(f"Missing required field: {field}")
    if "email" in data and "@" not in str(data.get("email", "")):
        errors.append("Invalid email format")
    return len(errors) == 0, errors


def step_enrich(data: dict) -> dict:
    """Step 2: Enrich the record with computed fields."""
    messages = [
        {"role": "user", "content": f"Add these computed fields to the record: product_category, is_high_value (>$500), formatted_date (YYYY-MM-DD). Return JSON.\n\nRecord: {json.dumps(data)}"},
    ]
    response = get_response(
        mock_file="07-multi-step-workflows/examples/mock_data/02_validate_enrich_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.1, max_tokens=300,
            response_format={"type": "json_object"},
        ),
    )
    content = get_mock_content(response)
    return json.loads(content)


# ============================================================
# STEP 3: Run validated pipeline
# ============================================================


def run_pipeline(raw_record: str) -> dict:
    """Run the full validated pipeline."""
    # Step 1: Parse
    print("   🔄 Step 1: Parsing...")
    parsed = step_parse(raw_record)
    print(f"      → Parsed {len(parsed)} fields")

    # Validate
    print("   🔍 Validating...")
    valid, errors = validate_parsed(parsed)
    if not valid:
        print(f"      ❌ Validation failed: {errors}")
        return {"error": errors, "stage": "validation"}
    print("      ✅ Validation passed")

    # Step 2: Enrich
    print("   🔄 Step 2: Enriching...")
    enriched = step_enrich(parsed)
    print(f"      → Added computed fields")

    return enriched


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Validation Pipeline Demo")
    print("=" * 60)

    print(f"\n📝 Input: \"{RAW_RECORD}\"")
    print("\n🔗 Running validated pipeline:")
    result = run_pipeline(RAW_RECORD)

    print(f"\n📋 Final output:")
    print(json.dumps(result, indent=2))

    print("\n✅ Module 07 Example 2 complete!")
