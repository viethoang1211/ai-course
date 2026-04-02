"""
Module 06 - Example 1: Analyze Test Results
============================================
Demonstrates using AI to analyze test execution results,
categorize failures, and generate an actionable summary.

Pain Point Solved: "Parsing test results and finding patterns is manual work"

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
# STEP 1: Simulate test execution results
# ============================================================

TEST_RESULTS = {
    "suite": "E-Commerce Integration Tests",
    "timestamp": "2025-03-15T08:30:00Z",
    "total": 45,
    "passed": 38,
    "failed": 5,
    "skipped": 2,
    "failures": [
        {
            "test": "test_checkout_with_valid_card",
            "class": "PaymentTests",
            "error": "TimeoutError: Payment gateway did not respond within 30s",
            "duration": 30.1,
        },
        {
            "test": "test_checkout_with_saved_card",
            "class": "PaymentTests",
            "error": "TimeoutError: Payment gateway did not respond within 30s",
            "duration": 30.2,
        },
        {
            "test": "test_refund_processing",
            "class": "PaymentTests",
            "error": "TimeoutError: Payment gateway did not respond within 30s",
            "duration": 30.0,
        },
        {
            "test": "test_product_search_pagination",
            "class": "SearchTests",
            "error": "AssertionError: Expected 20 results per page, got 19",
            "duration": 1.2,
        },
        {
            "test": "test_user_profile_update",
            "class": "UserTests",
            "error": "AssertionError: Expected status 200, got 500. Response: "
                     "{'error': 'database connection pool exhausted'}",
            "duration": 0.8,
        },
    ],
}

# ============================================================
# STEP 2: Ask AI to analyze failures
# ============================================================

ANALYSIS_PROMPT = """You are a senior QA engineer analyzing test results. Given these test
failures from a CI run, provide:

1. **Failure Clusters**: Group failures that likely share the same root cause
2. **Root Cause Analysis**: For each cluster, suggest the most likely cause
3. **Priority**: Which cluster to investigate first and why
4. **Action Items**: Specific next steps for the team

Test Suite: {suite}
Run Time: {timestamp}
Results: {passed} passed, {failed} failed, {skipped} skipped out of {total}

Failed Tests:
{failures}

Provide a concise, actionable analysis."""


def analyze_test_results(results: dict) -> str:
    """Analyze test results using AI to find patterns and root causes."""
    failures_text = "\n".join(
        f"- {f['class']}.{f['test']}: {f['error']} (took {f['duration']}s)"
        for f in results["failures"]
    )

    prompt = ANALYSIS_PROMPT.format(
        suite=results["suite"],
        timestamp=results["timestamp"],
        passed=results["passed"],
        failed=results["failed"],
        skipped=results["skipped"],
        total=results["total"],
        failures=failures_text,
    )

    messages = [{"role": "user", "content": prompt}]

    response = get_response(
        mock_file="06-test-result-analysis/examples/mock_data/01_analyze_test_results_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=1500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Display results summary
# ============================================================

def display_summary(results: dict):
    """Display a quick visual summary of test results."""
    total = results["total"]
    passed = results["passed"]
    failed = results["failed"]
    pass_rate = (passed / total) * 100

    bar_len = 40
    pass_blocks = int(bar_len * passed / total)
    fail_blocks = int(bar_len * failed / total)
    skip_blocks = bar_len - pass_blocks - fail_blocks

    bar = "█" * pass_blocks + "▓" * fail_blocks + "░" * skip_blocks
    print(f"  [{bar}] {pass_rate:.0f}% pass rate")
    print(f"  ✅ {passed} passed  ❌ {failed} failed  ⏭️ {results['skipped']} skipped")


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("📊 AI-POWERED TEST RESULT ANALYSIS")
    print("=" * 60)

    print(f"\n🔬 Suite: {TEST_RESULTS['suite']}")
    display_summary(TEST_RESULTS)

    print(f"\n❌ Failed Tests:")
    for f in TEST_RESULTS["failures"]:
        print(f"  • {f['class']}.{f['test']}")
        print(f"    Error: {f['error'][:60]}...")

    print("\n⏳ Analyzing failures with AI...")
    analysis = analyze_test_results(TEST_RESULTS)

    print("\n📋 AI Analysis:")
    print("-" * 60)
    print(analysis)

    print("\n" + "=" * 60)
    print("💡 Key Insight: AI clusters 3 payment timeouts together,")
    print("   identifying a single infrastructure issue behind 60% of")
    print("   failures — saving you from investigating each separately.")
    print("=" * 60)
