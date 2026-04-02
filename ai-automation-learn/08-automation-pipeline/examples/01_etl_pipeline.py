"""
Module 08 - Example 1: ETL Pipeline
======================================
Build a complete Extract-Transform-Load pipeline powered by AI.

Pain Point Solved: "Individual automation steps don't compose into reliable pipelines"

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
# STEP 1: Raw source data (Extract phase)
# ============================================================

RAW_RECORDS = [
    "Sarah Chen, sr. product mgr, TechCorp, sarah@techcorp.com, SF Bay Area",
    "Mike Johnson - Software Engineer II @ Startup Inc | mike.j@startup.io | NYC",
    "Lisa Park / VP of Engineering / BigCo (lisa.park@bigco.com) - Seattle, WA",
]

# ============================================================
# STEP 2: Transform phase — AI-powered normalization
# ============================================================


def extract_and_transform(raw: str) -> dict:
    """Transform raw record into structured format using AI."""
    messages = [
        {"role": "user", "content": f"Parse this contact record into JSON:\n{{\n  \"name\": \"Full Name\",\n  \"title\": \"Job Title (standardized)\",\n  \"company\": \"Company Name\",\n  \"email\": \"email\",\n  \"location\": \"City, State\"\n}}\n\nRecord: \"{raw}\""},
    ]

    response = get_response(
        mock_file="08-automation-pipeline/examples/mock_data/01_etl_transform_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.1, max_tokens=200,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"error": "transform_failed", "raw": raw}


# ============================================================
# STEP 3: Load phase — validate and store
# ============================================================

DATABASE = []  # Simulated database


def load_record(record: dict) -> bool:
    """Validate and load a record into the database."""
    required = ["name", "email", "company"]
    for field in required:
        if not record.get(field):
            return False

    DATABASE.append(record)
    return True


# ============================================================
# STEP 4: Full ETL pipeline with logging
# ============================================================


def run_etl(records: list[str]) -> dict:
    """Run the complete ETL pipeline."""
    stats = {"total": len(records), "success": 0, "failed": 0, "errors": []}

    for i, raw in enumerate(records, 1):
        print(f"\n   Record {i}/{len(records)}:")
        print(f"   📥 Extract: \"{raw[:50]}...\"")

        # Transform
        transformed = extract_and_transform(raw)
        if "error" in transformed:
            stats["failed"] += 1
            stats["errors"].append(f"Record {i}: transform failed")
            print(f"   ❌ Transform failed")
            continue
        print(f"   🔄 Transform: {transformed.get('name')} @ {transformed.get('company')}")

        # Load
        if load_record(transformed):
            stats["success"] += 1
            print(f"   📤 Load: ✅ Stored")
        else:
            stats["failed"] += 1
            stats["errors"].append(f"Record {i}: validation failed")
            print(f"   ❌ Load: validation failed")

    return stats


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("ETL Pipeline Demo")
    print("=" * 60)

    print(f"\n📊 Processing {len(RAW_RECORDS)} records...")
    stats = run_etl(RAW_RECORDS)

    print(f"\n{'='*40}")
    print(f"📊 Pipeline Results:")
    print(f"   Total: {stats['total']}")
    print(f"   Success: {stats['success']}")
    print(f"   Failed: {stats['failed']}")
    print(f"   Database records: {len(DATABASE)}")

    if DATABASE:
        print(f"\n📁 Database contents:")
        for rec in DATABASE:
            print(f"   • {rec.get('name')} ({rec.get('email')}) @ {rec.get('company')}")

    print("\n✅ Module 08 Example 1 complete!")
