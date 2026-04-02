"""
Module 05 - Example 2: Deduplicate Bug Reports
===============================================
Demonstrates using AI to detect duplicate bug reports by comparing
semantic similarity, even when they use different words.

Pain Point Solved: "Triaging and deduplicating bug reports wastes QA time"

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
# STEP 1: Define bug reports (some are duplicates)
# ============================================================

BUG_REPORTS = [
    {
        "id": "BUG-201",
        "title": "Can't upload files larger than 5MB",
        "description": "When I try to upload a 7MB document, the page crashes. "
                       "Tested on Chrome and Firefox, same result.",
    },
    {
        "id": "BUG-202",
        "title": "Payment fails with Amex cards",
        "description": "American Express credit cards are declined during checkout. "
                       "Visa and Mastercard work fine. Error: 'Card type not supported'.",
    },
    {
        "id": "BUG-203",
        "title": "Big files cause white screen on file upload",
        "description": "Uploading anything over 5MB results in a blank white screen. "
                       "Small files work fine. Browser shows memory error in console.",
    },
    {
        "id": "BUG-204",
        "title": "Search doesn't work with special characters",
        "description": "Typing 'naïve' in search returns nothing. Same for 'exposé'. "
                       "Non-accented versions return correct results.",
    },
    {
        "id": "BUG-205",
        "title": "Amex not accepted at payment step",
        "description": "Checkout won't process my American Express card. Getting declined "
                       "error. Other card brands seem to work.",
    },
    {
        "id": "BUG-206",
        "title": "Dashboard loads slowly on mobile",
        "description": "The main dashboard takes 8+ seconds to load on iPhone 14. "
                       "Desktop loads in under 2 seconds. Too many API calls on mobile.",
    },
]

# ============================================================
# STEP 2: Ask AI to find duplicate groups
# ============================================================

DEDUP_PROMPT = """You are a QA lead reviewing bug reports for duplicates. Analyze these
bug reports and identify which ones describe the SAME underlying issue.

Return a JSON object with:
- "duplicate_groups": array of groups, each containing:
  - "issue": brief description of the underlying issue
  - "bug_ids": array of bug IDs that are duplicates of each other
  - "primary": the bug ID that is the best-written report (keep this one)
  - "confidence": "high", "medium", or "low"
- "unique_bugs": array of bug IDs that have no duplicates

Bug Reports:
{bugs}

Return ONLY the JSON object."""


def find_duplicates(bugs: list) -> str:
    """Find duplicate bug reports using AI semantic analysis."""
    bugs_text = "\n\n".join(
        f"[{b['id']}] {b['title']}\n{b['description']}" for b in bugs
    )
    messages = [
        {"role": "user", "content": DEDUP_PROMPT.format(bugs=bugs_text)},
    ]

    response = get_response(
        mock_file="05-bug-report-analysis/examples/mock_data/02_deduplicate_reports_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=1000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Display deduplication results
# ============================================================

def display_duplicates(raw_result: str, bugs: list):
    """Parse and display duplicate detection results."""
    bug_titles = {b["id"]: b["title"] for b in bugs}

    try:
        start = raw_result.find("{")
        end = raw_result.rfind("}") + 1
        if start >= 0 and end > start:
            result = json.loads(raw_result[start:end])
        else:
            print(raw_result)
            return
    except json.JSONDecodeError:
        print(raw_result)
        return

    groups = result.get("duplicate_groups", [])
    unique = result.get("unique_bugs", [])

    print(f"\n🔍 Found {len(groups)} duplicate group(s):")
    for i, group in enumerate(groups, 1):
        conf = group.get("confidence", "?")
        conf_emoji = {"high": "🟢", "medium": "🟡", "low": "🟠"}.get(conf, "⚪")
        print(f"\n  Group {i}: {group.get('issue', '?')} ({conf_emoji} {conf} confidence)")
        print(f"  {'─' * 50}")
        for bid in group.get("bug_ids", []):
            marker = "⭐ KEEP" if bid == group.get("primary") else "   CLOSE"
            print(f"    {marker} [{bid}] {bug_titles.get(bid, '?')}")

    if unique:
        print(f"\n✅ Unique bugs (no duplicates): {', '.join(unique)}")

    total = len(bugs)
    dupes = sum(len(g["bug_ids"]) - 1 for g in groups)
    print(f"\n📊 Summary: {total} reports → {dupes} duplicates found → {total - dupes} unique issues")


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔍 AI-POWERED BUG REPORT DEDUPLICATION")
    print("=" * 60)

    print(f"\n📋 {len(BUG_REPORTS)} bug reports to analyze:")
    for bug in BUG_REPORTS:
        print(f"  [{bug['id']}] {bug['title']}")

    print("\n⏳ Analyzing for duplicates...")
    result = find_duplicates(BUG_REPORTS)

    display_duplicates(result, BUG_REPORTS)

    print("\n" + "=" * 60)
    print("💡 Key Insight: AI detects duplicates even when they use")
    print("   completely different words — 'white screen' vs 'page crashes',")
    print("   'Amex not accepted' vs 'Payment fails with Amex cards'.")
    print("=" * 60)
