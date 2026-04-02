"""
Module 08 - Example 2: Batch Processor
=========================================
Process multiple items with error handling and progress reporting.

Pain Point Solved: "Individual automation steps don't compose into reliable pipelines"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os
import json
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Batch of items to process
# ============================================================

SUPPORT_TICKETS = [
    {"id": "TKT-001", "text": "Can't log in after password reset. Error: 'invalid credentials'"},
    {"id": "TKT-002", "text": "Feature request: add dark mode to the dashboard"},
    {"id": "TKT-003", "text": "App crashes on iOS 17 when uploading photos larger than 5MB"},
    {"id": "TKT-004", "text": "How do I export my data as CSV?"},
    {"id": "TKT-005", "text": "Billing charge doubled this month. Account #AC-5678"},
]

# ============================================================
# STEP 2: Process single ticket
# ============================================================


def process_ticket(ticket: dict) -> dict:
    """Classify and enrich a single support ticket."""
    messages = [
        {"role": "user", "content": f"Analyze this support ticket. Return JSON:\n{{\"category\": \"bug|feature_request|question|billing\", \"priority\": \"low|medium|high|critical\", \"summary\": \"one line\"}}\n\nTicket: \"{ticket['text']}\""},
    ]

    response = get_response(
        mock_file="08-automation-pipeline/examples/mock_data/02_batch_process_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.1, max_tokens=150,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        result = json.loads(content)
        result["ticket_id"] = ticket["id"]
        result["processed_at"] = datetime.now().isoformat()
        return result
    except json.JSONDecodeError:
        return {"ticket_id": ticket["id"], "error": "processing_failed"}


# ============================================================
# STEP 3: Batch processor with error handling
# ============================================================


def batch_process(tickets: list[dict]) -> dict:
    """Process a batch of tickets with error handling and reporting."""
    results = {"processed": [], "failed": [], "stats": {}}
    start = datetime.now()

    for i, ticket in enumerate(tickets, 1):
        progress = f"[{i}/{len(tickets)}]"
        try:
            result = process_ticket(ticket)
            if "error" in result:
                results["failed"].append(result)
                print(f"   {progress} ❌ {ticket['id']}: processing error")
            else:
                results["processed"].append(result)
                print(f"   {progress} ✅ {ticket['id']}: {result.get('category')} ({result.get('priority')})")
        except Exception as e:
            results["failed"].append({"ticket_id": ticket["id"], "error": str(e)})
            print(f"   {progress} ❌ {ticket['id']}: {e}")

    elapsed = (datetime.now() - start).total_seconds()
    results["stats"] = {
        "total": len(tickets),
        "success": len(results["processed"]),
        "failed": len(results["failed"]),
        "duration_seconds": round(elapsed, 2),
    }

    return results


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Batch Processor Demo")
    print("=" * 60)

    print(f"\n📋 Processing {len(SUPPORT_TICKETS)} support tickets...\n")
    results = batch_process(SUPPORT_TICKETS)

    print(f"\n{'='*40}")
    print(f"📊 Batch Results:")
    stats = results["stats"]
    print(f"   Total: {stats['total']}")
    print(f"   Success: {stats['success']}")
    print(f"   Failed: {stats['failed']}")
    print(f"   Duration: {stats['duration_seconds']}s")

    if results["processed"]:
        categories = {}
        for r in results["processed"]:
            cat = r.get("category", "unknown")
            categories[cat] = categories.get(cat, 0) + 1
        print(f"\n   Categories: {categories}")

    print("\n✅ Module 08 Example 2 complete!")
