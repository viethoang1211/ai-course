"""
Module 06 - Example 2: Flaky Test Detection
============================================
Demonstrates using AI to detect flaky tests by analyzing
historical test results and identifying inconsistent patterns.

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
# STEP 1: Simulate historical test results (7 days)
# ============================================================

HISTORICAL_RESULTS = {
    "test_login_valid_user": {
        "results": ["pass", "pass", "pass", "pass", "pass", "pass", "pass"],
        "avg_duration": 0.5,
    },
    "test_checkout_payment": {
        "results": ["pass", "fail", "pass", "pass", "fail", "pass", "fail"],
        "avg_duration": 2.1,
    },
    "test_search_results_count": {
        "results": ["pass", "pass", "fail", "pass", "pass", "pass", "pass"],
        "avg_duration": 1.0,
    },
    "test_image_upload_large": {
        "results": ["fail", "pass", "fail", "pass", "fail", "pass", "fail"],
        "avg_duration": 8.3,
    },
    "test_notification_email": {
        "results": ["pass", "pass", "pass", "pass", "pass", "pass", "pass"],
        "avg_duration": 3.2,
    },
    "test_api_rate_limiting": {
        "results": ["pass", "fail", "pass", "fail", "pass", "fail", "pass"],
        "avg_duration": 5.0,
    },
    "test_database_migration": {
        "results": ["fail", "fail", "fail", "fail", "fail", "fail", "fail"],
        "avg_duration": 0.1,
    },
    "test_session_timeout": {
        "results": ["pass", "pass", "pass", "pass", "pass", "fail", "pass"],
        "avg_duration": 15.2,
    },
}

# ============================================================
# STEP 2: Calculate flakiness metrics
# ============================================================

def calculate_flakiness(results: dict) -> list:
    """Calculate flakiness score for each test."""
    tests = []
    for name, data in results.items():
        runs = data["results"]
        total = len(runs)
        failures = runs.count("fail")
        passes = runs.count("pass")

        # A test is flaky if it sometimes passes and sometimes fails
        if failures == 0 or passes == 0:
            flakiness = 0.0  # Consistently passing or consistently failing
        else:
            # Flakiness = how often the result flips
            flips = sum(1 for i in range(1, total) if runs[i] != runs[i - 1])
            flakiness = flips / (total - 1)

        tests.append({
            "name": name,
            "pass_rate": passes / total,
            "fail_rate": failures / total,
            "flakiness": flakiness,
            "avg_duration": data["avg_duration"],
            "pattern": "".join("✅" if r == "pass" else "❌" for r in runs),
        })

    return sorted(tests, key=lambda t: t["flakiness"], reverse=True)


# ============================================================
# STEP 3: Ask AI to analyze flaky test patterns
# ============================================================

FLAKY_ANALYSIS_PROMPT = """You are a QA engineer analyzing test stability. Review these tests
and their 7-day execution history. For each flaky test (inconsistent pass/fail),
suggest the most likely cause and a fix strategy.

Tests:
{tests}

For each flaky test, provide:
1. **Likely Cause**: Why this test is flaky (e.g., timing, external dependency, race condition)
2. **Evidence**: What in the pattern suggests this cause
3. **Fix Strategy**: Specific actions to stabilize the test

Focus only on the flaky tests (not consistently passing/failing ones)."""


def analyze_flaky_tests(test_metrics: list) -> str:
    """Ask AI to analyze flaky test patterns and suggest fixes."""
    flaky_tests = [t for t in test_metrics if t["flakiness"] > 0]
    if not flaky_tests:
        return "No flaky tests detected!"

    tests_text = "\n".join(
        f"- {t['name']}: {t['pattern']} "
        f"(pass rate: {t['pass_rate']:.0%}, avg duration: {t['avg_duration']}s)"
        for t in flaky_tests
    )

    messages = [
        {"role": "user", "content": FLAKY_ANALYSIS_PROMPT.format(tests=tests_text)}
    ]

    response = get_response(
        mock_file="06-test-result-analysis/examples/mock_data/02_flaky_test_detection_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=1500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🎯 FLAKY TEST DETECTION")
    print("=" * 60)

    print(f"\n📊 Analyzing {len(HISTORICAL_RESULTS)} tests over 7 days...")

    metrics = calculate_flakiness(HISTORICAL_RESULTS)

    print(f"\n{'Test':<30} {'7-Day Pattern':<16} {'Pass%':<7} {'Flaky':<6}")
    print("-" * 65)
    for t in metrics:
        flaky_indicator = "⚠️" if t["flakiness"] > 0.3 else "  "
        print(
            f"{t['name']:<30} {t['pattern']}  "
            f"{t['pass_rate']:.0%}   {flaky_indicator} {t['flakiness']:.0%}"
        )

    flaky_count = sum(1 for t in metrics if t["flakiness"] > 0)
    print(f"\n🔍 {flaky_count} flaky tests detected")

    print("\n⏳ Asking AI for root cause analysis...")
    analysis = analyze_flaky_tests(metrics)

    print("\n📋 AI Flakiness Analysis:")
    print("-" * 60)
    print(analysis)

    print("\n" + "=" * 60)
    print("💡 Key Insight: Flaky tests often correlate with long durations")
    print("   (timeouts) or external dependencies. AI can distinguish")
    print("   real bugs (consistently failing) from infrastructure issues.")
    print("=" * 60)
