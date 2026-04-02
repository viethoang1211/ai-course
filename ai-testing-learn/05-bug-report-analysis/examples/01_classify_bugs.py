"""
Module 05 - Example 1: Classify Bug Reports
============================================
Demonstrates using AI to automatically classify bug reports by
severity, component, and type — replacing manual triage.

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
# STEP 1: Define bug reports to classify
# ============================================================

BUG_REPORTS = [
    {
        "id": "BUG-101",
        "title": "App crashes when uploading file > 5MB",
        "description": "Steps to reproduce: 1. Go to upload page 2. Select a 6MB PDF "
                       "3. Click Upload. The app shows a white screen and the browser console "
                       "has an 'out of memory' error. Happens every time on Chrome 120.",
    },
    {
        "id": "BUG-102",
        "title": "Login button color is slightly off",
        "description": "The login button on the homepage appears as #3366FF instead of "
                       "the brand color #3355FF. Only noticeable on high-DPI displays. "
                       "Does not affect functionality.",
    },
    {
        "id": "BUG-103",
        "title": "Users can access admin panel without admin role",
        "description": "A regular user can navigate to /admin/dashboard directly and "
                       "see sensitive data including user emails and payment info. "
                       "No authentication check on the admin routes.",
    },
    {
        "id": "BUG-104",
        "title": "Search returns no results for accented characters",
        "description": "Searching for 'café' returns 0 results, but 'cafe' returns 15. "
                       "Same issue with 'résumé' vs 'resume'. Affects all text search fields.",
    },
]

# ============================================================
# STEP 2: Classify bugs using AI
# ============================================================

CLASSIFY_PROMPT = """You are a QA lead triaging bug reports. For each bug, classify it and return JSON.

Available components: Authentication, Upload, Search, UI/Design, Security, API, Database
Available severities: Critical, High, Medium, Low
Available types: Crash, Security, Functional, Visual, Performance

For each bug, output a JSON object with:
- id: the bug ID
- severity: one of the severities above
- component: one of the components above
- type: one of the types above
- priority_score: 1-10 (10 = fix immediately)
- reasoning: one sentence explaining your classification

Return as a JSON array.

Bug Reports:
{bugs}"""


def classify_bugs(bugs: list) -> str:
    """Classify bug reports using AI."""
    bugs_text = "\n\n".join(
        f"[{b['id']}] {b['title']}\n{b['description']}" for b in bugs
    )
    messages = [
        {"role": "user", "content": CLASSIFY_PROMPT.format(bugs=bugs_text)},
    ]

    response = get_response(
        mock_file="05-bug-report-analysis/examples/mock_data/01_classify_bugs_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=1500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Display classification results
# ============================================================

SEVERITY_EMOJI = {
    "Critical": "🔴",
    "High": "🟠",
    "Medium": "🟡",
    "Low": "🟢",
}


def display_classification(raw_result: str):
    """Parse and display bug classification in a readable format."""
    try:
        # Try to extract JSON from the response
        start = raw_result.find("[")
        end = raw_result.rfind("]") + 1
        if start >= 0 and end > start:
            classifications = json.loads(raw_result[start:end])
        else:
            print(raw_result)
            return
    except json.JSONDecodeError:
        print(raw_result)
        return

    # Sort by priority score (highest first)
    classifications.sort(key=lambda x: x.get("priority_score", 0), reverse=True)

    print(f"\n{'ID':<10} {'Severity':<12} {'Component':<15} {'Type':<12} {'Score':<6}")
    print("-" * 60)
    for c in classifications:
        sev = c.get("severity", "?")
        emoji = SEVERITY_EMOJI.get(sev, "⚪")
        print(
            f"{c['id']:<10} {emoji} {sev:<9} {c.get('component', '?'):<15} "
            f"{c.get('type', '?'):<12} {c.get('priority_score', '?'):<6}"
        )
        print(f"           💬 {c.get('reasoning', '')}")


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🐛 AI-POWERED BUG REPORT CLASSIFICATION")
    print("=" * 60)

    print(f"\n📋 {len(BUG_REPORTS)} bug reports to classify:")
    for bug in BUG_REPORTS:
        print(f"  [{bug['id']}] {bug['title']}")

    print("\n⏳ Classifying with AI...")
    result = classify_bugs(BUG_REPORTS)

    print("\n📊 Classification Results (sorted by priority):")
    print("-" * 60)
    display_classification(result)

    print("\n" + "=" * 60)
    print("💡 Key Insight: AI correctly identifies BUG-103 (security)")
    print("   as the highest priority, even though it has no 'crash'.")
    print("   Manual triage might rank the crash (BUG-101) higher.")
    print("=" * 60)
