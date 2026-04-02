"""
Module 04 - Example 1: Generate Test Data
==========================================
Uses AI to generate realistic test data sets (user profiles with addresses,
phone numbers, and membership details) based on a defined schema. The AI
produces culturally diverse, realistic records that look like production
data — far beyond what hand-crafted fixtures or basic factories produce.

Pain Point Solved: "Creating realistic test data is tedious and error-prone"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os
import json
import re

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Define the data schema
# ============================================================

USER_SCHEMA = {
    "id": "string, format USR-NNNN",
    "first_name": "string, 1-50 chars, real human names from diverse cultures",
    "last_name": "string, 1-50 chars, can include hyphens, apostrophes, accents",
    "email": "string, valid email format, varied domains (not all gmail.com)",
    "age": "integer, 18-80",
    "phone": "string, international format with country code",
    "address": {
        "street": "string, realistic street address including apt/unit variations",
        "city": "string, real city name",
        "state": "string, state/province/region",
        "zip": "string, postal code in local format",
        "country": "string, ISO 3166-1 alpha-2 code",
    },
    "membership": "string, one of: free, basic, premium, trial, student",
    "created_at": "string, ISO 8601 datetime in UTC",
}


def format_schema(schema: dict, indent: int = 0) -> str:
    """Format a schema dict into a readable string for the prompt."""
    lines = []
    for key, value in schema.items():
        prefix = "  " * indent
        if isinstance(value, dict):
            lines.append(f"{prefix}- {key}: (object)")
            lines.append(format_schema(value, indent + 1))
        else:
            lines.append(f"{prefix}- {key}: {value}")
    return "\n".join(lines)


# ============================================================
# STEP 2: Build the generation prompt
# ============================================================

GENERATION_PROMPT = """Generate exactly 5 realistic test user profiles as a JSON array.

Each record must match this schema:
{schema}

Requirements:
- Include names from at least 3 different cultures/languages
- Use realistic addresses from different countries
- Vary the membership types across records
- Include at least one name with accented characters or non-Latin script
- Include at least one email with a + sign or subdomain
- Make phone numbers follow the country's actual format
- All dates should be between 2023-01-01 and 2024-06-30

Return ONLY a JSON array of 5 objects, wrapped in ```json``` code fences.
"""


def generate_test_data(schema: dict, count: int = 5) -> list:
    """Use AI to generate realistic test data matching the schema."""
    schema_text = format_schema(schema)
    messages = [
        {
            "role": "user",
            "content": GENERATION_PROMPT.format(schema=schema_text),
        },
    ]

    response = get_response(
        mock_file="04-test-data-generation/examples/mock_data/01_generate_test_data_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.8,
            max_tokens=3000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Parse and validate the AI response
# ============================================================

def extract_json_from_response(text: str) -> list:
    """Extract JSON array from AI response, handling code fences."""
    json_match = re.search(r"```(?:json)?\s*\n?(.*?)\n?```", text, re.DOTALL)
    if json_match:
        text = json_match.group(1).strip()
    return json.loads(text)


def validate_record(record: dict) -> list:
    """Validate a single record against basic schema rules."""
    issues = []
    if not record.get("id", "").startswith("USR-"):
        issues.append(f"id '{record.get('id')}' doesn't match USR-NNNN format")
    if not record.get("email") or "@" not in record.get("email", ""):
        issues.append(f"email '{record.get('email')}' is invalid")
    age = record.get("age", 0)
    if not isinstance(age, int) or age < 18 or age > 80:
        issues.append(f"age {age} is out of range 18-80")
    if not record.get("address", {}).get("country"):
        issues.append("missing country in address")
    membership = record.get("membership", "")
    if membership not in ("free", "basic", "premium", "trial", "student"):
        issues.append(f"invalid membership: '{membership}'")
    return issues


# ============================================================
# STEP 4: Analyze data diversity
# ============================================================

def analyze_diversity(records: list) -> dict:
    """Analyze how diverse the generated data set is."""
    countries = set()
    memberships = set()
    has_unicode = False
    for r in records:
        countries.add(r.get("address", {}).get("country", "??"))
        memberships.add(r.get("membership", ""))
        name = r.get("first_name", "") + r.get("last_name", "")
        if any(ord(c) > 127 for c in name):
            has_unicode = True
    return {
        "unique_countries": len(countries),
        "countries": sorted(countries),
        "unique_memberships": len(memberships),
        "has_unicode_names": has_unicode,
        "record_count": len(records),
    }


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("📊 AI TEST DATA GENERATOR — REALISTIC USER PROFILES")
    print("=" * 60)

    print("\n📋 Schema:")
    print(format_schema(USER_SCHEMA))

    print("\n⏳ Generating 5 realistic user profiles...")
    raw_response = generate_test_data(USER_SCHEMA)

    records = extract_json_from_response(raw_response)
    print(f"\n✅ Generated {len(records)} records")

    print("\n👤 Generated Profiles:")
    print("-" * 60)
    for i, record in enumerate(records, 1):
        name = f"{record['first_name']} {record['last_name']}"
        addr = record.get("address", {})
        city_country = f"{addr.get('city', '?')}, {addr.get('country', '?')}"
        print(f"  {i}. {name} ({record.get('email', '?')})")
        print(f"     📍 {city_country}  |  🏷️ {record.get('membership', '?')}")
        issues = validate_record(record)
        if issues:
            for issue in issues:
                print(f"     ⚠️  {issue}")
        else:
            print(f"     ✅ All validations passed")

    print("\n📈 Diversity Analysis:")
    diversity = analyze_diversity(records)
    print(f"   🌍 Countries: {', '.join(diversity['countries'])} ({diversity['unique_countries']} unique)")
    print(f"   🏷️  Memberships: {diversity['unique_memberships']} different types")
    print(f"   🔤 Unicode names: {'Yes' if diversity['has_unicode_names'] else 'No'}")

    print("\n💡 Tip: AI generates diverse, realistic data that mirrors")
    print("   production patterns — no more copy-pasted John Does.")
    print("=" * 60)
