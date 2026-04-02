"""
Module 08 - Example 2: Continuous AI Testing
=============================================
Simulates a continuous AI-assisted testing workflow that processes
multiple code changes and accumulates test intelligence over time.

Pain Point Solved: "Individual AI testing tools don't work together"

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
# STEP 1: Simulate a day of CI/CD activity
# ============================================================

CI_EVENTS = [
    {
        "time": "09:15",
        "type": "push",
        "commit": "Add email validation to signup form",
        "author": "alice",
        "test_results": {"total": 120, "passed": 120, "failed": 0},
    },
    {
        "time": "11:30",
        "type": "push",
        "commit": "Refactor database connection pooling",
        "author": "bob",
        "test_results": {"total": 120, "passed": 115, "failed": 5},
    },
    {
        "time": "14:00",
        "type": "push",
        "commit": "Add product image zoom feature",
        "author": "carol",
        "test_results": {"total": 120, "passed": 118, "failed": 2},
    },
    {
        "time": "16:45",
        "type": "push",
        "commit": "Fix cart total rounding error",
        "author": "dave",
        "test_results": {"total": 120, "passed": 120, "failed": 0},
    },
]

# ============================================================
# STEP 2: AI-powered daily test intelligence
# ============================================================

DAILY_ANALYSIS_PROMPT = """You are an AI QA analyst generating a daily test intelligence report.
Analyze these CI/CD events from today and provide:

1. **Daily Health Score** (0-100): Overall testing health
2. **Risk Events**: Which pushes introduced failures
3. **Patterns**: Any concerning trends
4. **Recommendations**: Top 3 action items for tomorrow

CI/CD Events:
{events}

Provide a concise daily report."""


def generate_daily_report(events: list) -> str:
    """Generate an AI-powered daily test intelligence report."""
    events_text = "\n".join(
        f"[{e['time']}] {e['type'].upper()} by {e['author']}: {e['commit']}\n"
        f"  Tests: {e['test_results']['passed']}/{e['test_results']['total']} passed, "
        f"{e['test_results']['failed']} failed"
        for e in events
    )

    messages = [
        {"role": "user", "content": DAILY_ANALYSIS_PROMPT.format(events=events_text)},
    ]

    response = get_response(
        mock_file="08-ai-testing-pipeline/examples/mock_data/02_continuous_ai_testing_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=1000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Display timeline and report
# ============================================================

def display_timeline(events: list):
    """Display a visual timeline of CI events."""
    for event in events:
        results = event["test_results"]
        status = "✅" if results["failed"] == 0 else "❌"
        bar_len = 20
        pass_pct = results["passed"] / results["total"]
        blocks = int(bar_len * pass_pct)
        bar = "█" * blocks + "░" * (bar_len - blocks)

        print(f"  {event['time']} {status} [{bar}] {event['commit'][:40]}")
        if results["failed"] > 0:
            print(f"         ⚠️  {results['failed']} failures detected")


def compute_metrics(events: list) -> dict:
    """Compute daily testing metrics."""
    total_runs = sum(e["test_results"]["total"] for e in events)
    total_passed = sum(e["test_results"]["passed"] for e in events)
    total_failed = sum(e["test_results"]["failed"] for e in events)
    clean_pushes = sum(1 for e in events if e["test_results"]["failed"] == 0)

    return {
        "total_test_runs": total_runs,
        "overall_pass_rate": total_passed / total_runs * 100,
        "total_failures": total_failed,
        "clean_pushes": f"{clean_pushes}/{len(events)}",
        "pushes_with_failures": len(events) - clean_pushes,
    }


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("📈 CONTINUOUS AI TESTING — DAILY REPORT")
    print("=" * 60)
    print(f"  Date: 2025-03-15 | Events: {len(CI_EVENTS)}")

    print("\n📅 CI/CD Timeline:")
    print("-" * 60)
    display_timeline(CI_EVENTS)

    print("\n📊 Daily Metrics:")
    metrics = compute_metrics(CI_EVENTS)
    for key, value in metrics.items():
        label = key.replace("_", " ").title()
        print(f"  {label}: {value}{'%' if 'rate' in key else ''}")

    print("\n⏳ Generating AI daily intelligence report...")
    report = generate_daily_report(CI_EVENTS)

    print("\n📋 AI Daily Test Intelligence Report:")
    print("-" * 60)
    print(report)

    print("\n" + "=" * 60)
    print("💡 Key Insight: Continuous AI analysis catches patterns that")
    print("   individual test runs miss — like recurring failures from")
    print("   specific authors or increasing failure rates over time.")
    print("=" * 60)
