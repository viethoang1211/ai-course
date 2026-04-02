"""
Module 04 - Example 2: Edge Case Data Generation
=================================================
Uses AI to generate edge case test data that targets boundary values,
unicode characters, special characters, and format violations for each
field in a schema. Given field constraints, AI generates the tricky
inputs that break real systems — the ones testers forget to include.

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
# STEP 1: Define field constraints
# ============================================================

FIELD_CONSTRAINTS = [
    {
        "field": "first_name",
        "type": "string",
        "required": True,
        "min_length": 1,
        "max_length": 50,
        "description": "User first name — displayed in UI and stored in database",
    },
    {
        "field": "email",
        "type": "string",
        "required": True,
        "format": "email (RFC 5321)",
        "max_length": 254,
        "description": "Login email — used for authentication and notifications",
    },
    {
        "field": "age",
        "type": "integer",
        "required": True,
        "min_value": 18,
        "max_value": 120,
        "description": "User age — must be legal adult, validated server-side",
    },
    {
        "field": "zip",
        "type": "string",
        "required": False,
        "format": "US ZIP code (5 digits) or ZIP+4 (NNNNN-NNNN)",
        "description": "Postal code for shipping address",
    },
    {
        "field": "phone",
        "type": "string",
        "required": False,
        "format": "International format with country code (E.164)",
        "description": "Contact phone number — displayed and used for SMS",
    },
]


def format_constraints(constraints: list) -> str:
    """Format field constraints into a readable string for the prompt."""
    lines = []
    for c in constraints:
        lines.append(f"Field: {c['field']}")
        for key, val in c.items():
            if key != "field":
                lines.append(f"  {key}: {val}")
        lines.append("")
    return "\n".join(lines)


# ============================================================
# STEP 2: Build the edge case prompt
# ============================================================

EDGE_CASE_PROMPT = """You are a security-minded QA engineer generating edge case test data.

For EACH field below, generate test values in these categories:
- **boundary**: Values at, just below, and just above min/max limits
- **unicode**: Non-ASCII characters (accented, CJK, Arabic, emoji)
- **special_characters**: Injection payloads (XSS, SQL), reserved chars
- **format**: Valid-looking but technically invalid or unusual formats

Field Constraints:
{constraints}

Return a JSON object (in ```json``` code fences) with this structure:
{{
  "field_edge_cases": [
    {{
      "field": "<field_name>",
      "category": "<category>",
      "test_values": [
        {{"value": "<test_value>", "reason": "<why this breaks things>"}}
      ]
    }}
  ],
  "summary": {{
    "total_edge_cases": <count>,
    "categories": [<list of categories>],
    "fields_covered": [<list of fields>],
    "risk_areas": [<list of risk categories>]
  }}
}}

Generate at least 4 test values per field per applicable category.
Focus on values that actually break real-world systems.
"""


def generate_edge_cases(constraints: list) -> str:
    """Use AI to generate edge case test data for the given field constraints."""
    constraints_text = format_constraints(constraints)
    messages = [
        {
            "role": "user",
            "content": EDGE_CASE_PROMPT.format(constraints=constraints_text),
        },
    ]

    response = get_response(
        mock_file="04-test-data-generation/examples/mock_data/02_edge_case_data_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=4000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Parse and organize edge cases
# ============================================================

def extract_json_from_response(text: str) -> dict:
    """Extract JSON object from AI response, handling code fences."""
    json_match = re.search(r"```(?:json)?\s*\n?(.*?)\n?```", text, re.DOTALL)
    if json_match:
        text = json_match.group(1).strip()
    return json.loads(text)


def group_by_field(edge_cases: dict) -> dict:
    """Group edge cases by field name for easier review."""
    grouped = {}
    for entry in edge_cases.get("field_edge_cases", []):
        field = entry["field"]
        if field not in grouped:
            grouped[field] = []
        for tv in entry.get("test_values", []):
            grouped[field].append({
                "category": entry["category"],
                "value": tv["value"],
                "reason": tv["reason"],
            })
    return grouped


# ============================================================
# STEP 4: Risk assessment
# ============================================================

RISK_KEYWORDS = {
    "high": ["injection", "XSS", "overflow", "drop table", "script"],
    "medium": ["unicode", "encoding", "boundary", "whitespace"],
    "low": ["format", "length", "empty"],
}


def assess_risk(reason: str) -> str:
    """Classify a test case risk level based on its reason."""
    reason_lower = reason.lower()
    for level, keywords in RISK_KEYWORDS.items():
        if any(kw in reason_lower for kw in keywords):
            return level
    return "low"


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔥 AI EDGE CASE GENERATOR — BREAK YOUR SYSTEM")
    print("=" * 60)

    print(f"\n📋 Field Constraints ({len(FIELD_CONSTRAINTS)} fields):")
    for c in FIELD_CONSTRAINTS:
        req = "required" if c.get("required") else "optional"
        print(f"   • {c['field']} ({c['type']}, {req})")

    print("\n⏳ Generating edge case test data...")
    raw_response = generate_edge_cases(FIELD_CONSTRAINTS)

    edge_data = extract_json_from_response(raw_response)
    grouped = group_by_field(edge_data)

    print("\n🎯 Edge Cases by Field:")
    print("-" * 60)
    for field, cases in grouped.items():
        print(f"\n  📌 {field} ({len(cases)} edge cases)")
        for case in cases:
            risk = assess_risk(case["reason"])
            risk_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}[risk]
            value_str = str(case["value"])
            if len(value_str) > 40:
                value_str = value_str[:37] + "..."
            print(f"     {risk_icon} [{case['category']}] {value_str!r}")
            print(f"        → {case['reason']}")

    summary = edge_data.get("summary", {})
    print("\n" + "=" * 60)
    print("📊 Summary:")
    print(f"   🧪 Total edge cases: {summary.get('total_edge_cases', '?')}")
    print(f"   📁 Fields covered: {', '.join(summary.get('fields_covered', []))}")
    print(f"   🏷️  Categories: {', '.join(summary.get('categories', []))}")

    risk_areas = summary.get("risk_areas", [])
    if risk_areas:
        print(f"   ⚠️  Risk areas: {', '.join(risk_areas)}")

    high_risk = sum(
        1 for cases in grouped.values()
        for c in cases if assess_risk(c["reason"]) == "high"
    )
    if high_risk > 0:
        print(f"\n🚨 {high_risk} high-risk edge cases found — prioritize these!")

    print("\n💡 Tip: Feed these edge cases into your test framework to catch")
    print("   validation gaps before production users find them.")
    print("=" * 60)
